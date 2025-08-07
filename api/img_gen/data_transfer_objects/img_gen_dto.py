from pydantic import BaseModel

class ImgGenDTO(BaseModel):
  prompt: str = ""
  negative_prompt: str = None
  stable_diffusion_model: str = "sd_xl_realisticvision"
  ip_adapter_model: str = None
  ip_adapter_scale: str = 0.5
  ip_adapter_image: str = None
  control_model: str = None
  control_image: str = None
  control_guidance_scale: int = 1
  num_inference_steps: int = 30
  guidance_scale: int = 8
  seed: int = 42
  width: int = 512
  height: int = 512
  scheduler: str = "ddim"