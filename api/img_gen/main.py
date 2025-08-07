from fastapi import FastAPI, File, UploadFile, Form
from fastapi.responses import StreamingResponse, FileResponse
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from typing import Optional

from img_gen.data_transfer_objects.img_gen_dto import ImgGenDTO
from img_gen.services.imggen import ImgGen

import io
import shutil
import json

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
    allow_credentials=True
)

# app.mount("/app", StaticFiles(directory="img_gen/frontend", html=True), name="frontend")
# Sirve los assets (JS, CSS)
app.mount("/assets", StaticFiles(directory="img_gen/frontend/assets"), name="assets")

# Sirve el index.html manualmente
@app.get("/")
def read_index():
    return FileResponse("img_gen/frontend/index.html")

@app.post("/generate")
async def generate(data: Optional[str] = Form(None), ip_adapter_image: Optional[UploadFile] = File(None), control_image: Optional[UploadFile] = File(None)):
    request = json.loads(data)

    dto = ImgGenDTO()
    dto.prompt = request["prompt"]
    dto.negative_prompt = request["negative_prompt"]
    dto.stable_diffusion_model = request["stable_diffusion_model"]
    if "ip_adapter_model" in request:
        dto.ip_adapter_model = request["ip_adapter_model"]
    dto.ip_adapter_scale = float(request["ip_adapter_scale"])
    if "control_model" in request:
        dto.control_model = request["control_model"]
    dto.control_guidance_scale = float(request["control_guidance_scale"])
    dto.num_inference_steps = int(request["num_inference_steps"])
    dto.guidance_scale = float(request["guidance_scale"])
    dto.seed = int(request["seed"])
    dto.width = int(request["width"])
    dto.height = int(request["height"])
    if "scheduler" in request:
        dto.scheduler = request["scheduler"]
    else:
        dto.scheduler = None

    if ip_adapter_image is not None:
        path_ip_adapter = f"./img_gen/storage/{ip_adapter_image.filename}"
        with open(path_ip_adapter, "wb") as buffer:
            shutil.copyfileobj(ip_adapter_image.file, buffer)
            dto.ip_adapter_image = path_ip_adapter
    
    if control_image is not None:
        path_controlnet = f"./img_gen/storage/{control_image.filename}"
        with open(path_controlnet, "wb") as buffer:
            shutil.copyfileobj(control_image.file, buffer)
            dto.control_image = path_controlnet

    generator = ImgGen()

    img = generator.generate(dto)
    buffer = io.BytesIO()
    img.save(buffer, format="PNG")
    buffer.seek(0)
    print("Returning response")
    return StreamingResponse(buffer, media_type="image/png")
