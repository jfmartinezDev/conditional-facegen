from diffusers import StableDiffusionXLImg2ImgPipeline, AutoencoderKL, StableDiffusionPipeline
from static.models import StableDiffusionModels
import torch
import PIL
import gc

class PicturePeopleGenerator:
  """
  Class to generate pictures of people.
  Uses Stable Diffusion 1.4, 1.5 and XL models.
  """

  _default_negative_prompt="ugly, tiling, poorly drawn hands, poorly drawn fingers, deformed, distorted, disfigured, extra fingers, mutated hands, bad anatomy, bad proportions, blurry, low quality, fused fingers"
  _device=None
  _pipe=None

  def __init__(self):
    device = "cuda" if torch.cuda.is_available() else "cpu"
    if self._vae is None:
      self._vae = AutoencoderKL.from_pretrained(
        "stabilityai/sd-vae-ft-mse",
        torch_dtype=torch.float16 if torch.cuda.is_available() else None
      )
    if self._stable_diffusion is None and self._vae is not None:
      self._stable_diffusion = StableDiffusionPipeline.from_pretrained(
        "SG161222/Realistic_Vision_V5.1_noVAE",
        vae=self._vae,
        torch_dtype=torch.float16 if torch.cuda.is_available() else None,
        safety_checker=None
      ).to(device)
    if self._stable_diffusion_improved is None:
      self._stable_diffusion_improved = StableDiffusionXLImg2ImgPipeline.from_pretrained(
        "glides/epicrealismxl",
        torch_dtype=torch.float16 if torch.cuda.is_available() else None,
        use_safetensors=True
      ).to(device)

  def create_img(self, prompt, negative_prompt=None, stable_diffusion_model="runwayml/stable-diffusion-v1-5", num_inference_steps = 30, prompt_guidance_scale = 8, height = 512, width = 512):
    """
    Create an image from a prompt.
    Uses a negative prompt to avoid low quality images.
    Can reuse a base image to change the style, scene, etc.
    Returns the image.
    """
    stable_diffusion = StableDiffusionPipeline.from_pretrained(
      stable_diffusion_model,
      torch_dtype=torch.float16,
      scheduler=self._get_noise_scheduler(),
      vae=self._get_vae(),
      feature_extractor=None,
      safety_checker=None
    )
    return self._stable_diffusion(
      prompt=prompt,

      negative_prompt= self._default_negative_prompt if negative_prompt == None else (self._default_negative_prompt + " " + negative_prompt),
      num_inference_steps=num_inference_steps,
      guidance_scale=prompt_guidance_scale,
      height=height,
      width=width
    ).images[0]
  
  def _load_model(self, model: str, ):
    if model == 1:
      print('t')
  
  # def create_img(self, prompt, negative_prompt=None, img_base = None, num_inference_steps = 30, guidance_scale = 8, height = 512, width = 512):
  #   """
  #   Create an image from a prompt.
  #   Uses a negative prompt to avoid low quality images.
  #   Can reuse a base image to change the style, scene, etc.
  #   Returns the image.
  #   """
  #   if isinstance(img_base, str):
  #     img_base = PIL.Image.open(img_base)
  #   return self._stable_diffusion(
  #     prompt=prompt,
  #     image=img_base,
  #     negative_prompt= self._default_negative_prompt if negative_prompt == None else negative_prompt,
  #     num_inference_steps=num_inference_steps,
  #     guidance_scale=guidance_scale,
  #     height=height,
  #     width=width
  #   ).images[0]

  def improve_result(self, prompt, img_base, negative_prompt=None, num_inference_steps = 30, guidance_scale = 8, height = 512, width = 512):
    """
    Improve a base image.
    Prompt is not used to change style, scene, etc.
    Uses a negative prompt to avoid low quality images.
    Returns the image.
    """
    if isinstance(img_base, str):
      img_base = PIL.Image.open(img_base)
    return self._stable_diffusion_improved(
      prompt=prompt,
      image=img_base,
      negative_prompt= self._default_negative_prompt if negative_prompt == None else negative_prompt,
      num_inference_steps=num_inference_steps,
      guidance_scale=guidance_scale,
      height=height,
      width=width
    ).images[0]