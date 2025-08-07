import cv2
from insightface.app import FaceAnalysis
from deepface import DeepFace
import torch

class FacePropExtractor:

  _instance = None
  _engine = None

  def get_instance():
    if FacePropExtractor._instance is None:
      FacePropExtractor._instance = FacePropExtractor()
    return FacePropExtractor._instance

  def __init__(self):
    self._engine = FaceAnalysis(name='buffalo_l')
    self._engine.prepare(ctx_id=0 if torch.cuda.is_available() else -1, det_size=(640, 640))

  def detect_faces(self, image_path):
    img = self._prepare_image(image_path)
    img
    faces = self._get_faces(img)
    for idx, face in enumerate(faces):
      box = face.bbox.astype(int)
      cv2.rectangle(img, (box[0], box[1]), (box[2], box[3]), (0, 255, 0), 2)
    return img

  def get_json_face_properties(self, image_path):
    img = self._prepare_image(image_path)
    faces = self._get_faces(img)
    faces_images = self._get_image_faces(img, faces)
    json = list()
    try:
      for idx, face in enumerate(faces):
        deep_result = DeepFace.analyze(faces_images[idx], actions=["emotion", "race"], enforce_detection=False)
        json.append({
          "id": idx + 1,
          "age": face.age,
          "pose": {
            "yaw": "right" if face.pose[0] > 0 else "left",
            "pitch": "up" if face.pose[1] > 0 else "down",
            "roll": "right" if face.pose[2] > 0 else "left"
          },
          "gender": "male" if face.gender == 1 else "female",
          "embedding": face.embedding.shape,
          "emotion": deep_result[0]['dominant_emotion'],
          "race": deep_result[0]['dominant_race']
        })
    except Exception as e:
      print("Error con DeepFace:", e)
    return json

  def _prepare_image(self, image_path):
    img = cv2.imread(image_path)
    return cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

  def _get_faces(self, img):
    faces = self._engine.get(img)
    return faces

  def _get_image_faces(self, img, faces):
    list_faces = []
    for idx, face in enumerate(faces):
      box = face.bbox.astype(int)
      x1 = box[0] if box[0] > 0 else 0
      y1 = box[1] if box[1] > 0 else 0
      x2 = box[2] if box[2] > 0 else 0
      y2 = box[3] if box[3] > 0 else 0
      face_img = img[y1:y2, x1:x2]
      list_faces.append(face_img)
    return list_faces