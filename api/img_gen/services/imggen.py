from diffusers import (StableDiffusionPipeline, StableDiffusionXLPipeline, StableDiffusionControlNetPipeline, 
                       StableDiffusionXLControlNetPipeline, AutoencoderKL, DDIMScheduler, ControlNetModel, 
                       EulerAncestralDiscreteScheduler, DPMSolverMultistepScheduler)
from ip_adapter import IPAdapter, IPAdapterXL, IPAdapterFull, IPAdapterPlus
import torch
import PIL
import gc
from img_gen.static.models import StableDiffusionModels, IPAdapterModels
from img_gen.data_transfer_objects.img_gen_dto import ImgGenDTO

class ImgGen:
  """
  Class to generate new pictures using Stable Diffusion models.
  """

  # Negative prompt
  _default_negative_prompt="ugly, nudes, naked, tiling, poorly drawn hands, poorly drawn fingers, deformed, distorted, disfigured, extra fingers, mutated hands, bad anatomy, bad proportions, blurry, low quality, fused fingers"

  # Models in memory
  _pipe=None
  _controlnet=None
  _ip_adapter=None

  # VAE for Realistic_Vision_V5 model
  _vae=None

  # Indicates if system has GPU available
  _device=None

  # Instance (Singleton)
  _instance=None

  _base_path_models = "./img_gen/models/"

  def __new__(cls):
    """
    Singleton class.
    Creates a new instance of the class if it doesn't exist.
    Returns the existing instance if it already exists.
    """
    if cls._instance is None:
      cls._instance = super(ImgGen, cls).__new__(cls)
    return cls._instance

  def __init__(self):
    """
    Set device to GPU if available.
    """
    print(torch.version.cuda)  # debe mostrar versión CUDA instalada
    print(torch.cuda.is_available())
    print(torch.cuda.device_count())
    self._device = "cuda" if torch.cuda.is_available() else "cpu"
    print(self._device)

  def generate(self, dto: ImgGenDTO):
    """
    Generate a new picture using the given DTO.
    """
    self._build_pipeline(dto.stable_diffusion_model, dto.control_model)
    print("Pipeline created...")
    if dto.scheduler is not None:
      self._set_scheduler(dto.scheduler)
      print("Scheduler added")
    if dto.ip_adapter_model is not None:
      self._set_ip_adapter(dto.ip_adapter_model)
      print("IP-Adapter set")
      return self._generate_using_ip_adapter(dto)
    print("No IP-Adapter")
    return self._generate_using_stable_diffusion(dto)

  def _generate_using_stable_diffusion(self, dto: ImgGenDTO):
    if dto.control_model is not None:
      if dto.control_image is None or isinstance(dto.control_image, str) == False:
        raise Exception("Control image is required")
      control_image = PIL.Image.open(dto.control_image)
      control_image = control_image.resize((dto.width, dto.height))
      print("SD + Controlnet")
      return self._pipe(
        prompt=dto.prompt,
        image=control_image,
        control_guidance_scale=dto.control_guidance_scale,
        negative_prompt=self._default_negative_prompt if dto.negative_prompt == None else self._default_negative_prompt + ' ' + dto.negative_prompt,
        num_inference_steps=dto.num_inference_steps,
        guidance_scale=dto.guidance_scale,
        seed=dto.seed,
        height=dto.height,
        width=dto.width
      ).images[0]
    print("SD")
    return self._pipe(
      prompt=dto.prompt,
      negative_prompt=self._default_negative_prompt if dto.negative_prompt == None else self._default_negative_prompt + ' ' + dto.negative_prompt,
      num_inference_steps=dto.num_inference_steps,
      guidance_scale=dto.guidance_scale,
      seed=dto.seed,
      height=dto.height,
      width=dto.width
    ).images[0]

  def _generate_using_ip_adapter(self, dto: ImgGenDTO):
    if dto.ip_adapter_image is None or isinstance(dto.ip_adapter_image, str) == False:
      raise Exception("IP Adapter image is required")
    ip_adapter_image = PIL.Image.open(dto.ip_adapter_image)
    ip_adapter_image = ip_adapter_image.resize((dto.width, dto.height))
    if dto.control_model is not None:
      if dto.control_image is None or isinstance(dto.control_image, str) == False:
        raise Exception("Control image is required")
      control_image = PIL.Image.open(dto.control_image)
      control_image = control_image.resize((dto.width, dto.height))
      print("Control Image no Img2Img")
      return self._ip_adapter.generate(
        prompt=dto.prompt,
        image=control_image,
        pil_image=ip_adapter_image,
        scale=dto.ip_adapter_scale,
        control_image=control_image,
        control_guidance_scale=dto.control_guidance_scale,
        negative_prompt=self._default_negative_prompt if dto.negative_prompt == None else self._default_negative_prompt + ' ' + dto.negative_prompt,
        num_inference_steps=dto.num_inference_steps,
        guidance_scale=dto.guidance_scale,
        num_samples=1,
        seed=dto.seed,
        height=dto.height,
        width=dto.width
      )[0]
    print("IP-Adapter no control net")
    return self._ip_adapter.generate(
      prompt=dto.prompt,
      pil_image=ip_adapter_image,
      scale=dto.ip_adapter_scale,
      negative_prompt=self._default_negative_prompt if dto.negative_prompt == None else self._default_negative_prompt + ' ' + dto.negative_prompt,
      num_inference_steps=dto.num_inference_steps,
      guidance_scale=dto.guidance_scale,
      seed=dto.seed,
      num_samples=1,
      height=dto.height,
      width=dto.width
    )[0]

  def _build_pipeline(self, stable_diffusion_model: str = "sd_xl_realisticvision", controlnet: str = None):
    """
    Set the Stable Diffusion model to use.
    If ControlNet model name is provided it will be added.
    """
    self._reset_pipe()
    print("Pipe reset")
    self._set_pipe(stable_diffusion_model, controlnet)
    print("Pipe set")

  def _get_pipeline_class(self, model_type, controlnet):
    """
    Get the Stable Diffusion pipeline.
    """
    match model_type:
      case 'sd':
        if controlnet is not None:
          print(f"{controlnet}")
          return StableDiffusionControlNetPipeline
        return StableDiffusionPipeline
      case 'sdxl':
        if controlnet is not None:
          return StableDiffusionXLControlNetPipeline
        return StableDiffusionXLPipeline
      case _:
        return None

  def _set_pipe(self, stable_diffusion_model, controlnet):
    """
    Load the Stable Diffusion model.
    """
    model_name, model_type = StableDiffusionModels.get(stable_diffusion_model)
    pipeline = self._get_pipeline_class(model_type, controlnet)
    print(f"{self._base_path_models}{stable_diffusion_model}")
    if stable_diffusion_model == 'sd_xl_realisticvision' or stable_diffusion_model == 'sd_xl_realisticvision_api' or stable_diffusion_model == 'sd_v15':
      self._set_vae()
      if controlnet is not None:
        print(f"{controlnet}")
        self._set_controlnet(controlnet)
        self._pipe = pipeline.from_pretrained(
          f"{self._base_path_models}{stable_diffusion_model}",
          vae=self._vae,
          controlnet=self._controlnet,
          torch_dtype=torch.float16 if torch.cuda.is_available() else None,
          safety_checker=None,
          use_safetensors=True).to(self._device)
        return
      self._pipe = pipeline.from_pretrained(
        f"{self._base_path_models}{stable_diffusion_model}",
        vae=self._vae,
        torch_dtype=torch.float16 if torch.cuda.is_available() else None,
        safety_checker=None,
        use_safetensors=True).to(self._device)
      return
    if controlnet is not None:
      self._set_controlnet(controlnet)
      self._pipe = pipeline.from_pretrained(
        f"{self._base_path_models}{stable_diffusion_model}",
        controlnet=self._controlnet,
        torch_dtype=torch.float16 if torch.cuda.is_available() else None,
        safety_checker=None,
        use_safetensors=True).to(self._device)
      return
    self._pipe = pipeline.from_pretrained(
      f"{self._base_path_models}{stable_diffusion_model}",
      torch_dtype=torch.float16 if torch.cuda.is_available() else None,
      safety_checker=None,
      use_safetensors=True).to(self._device)

  def _set_controlnet(self, controlnet):
    print(f"{self._base_path_models}{controlnet}")
    if self._controlnet is None:
      print(f"{self._base_path_models}{controlnet}")
      self._controlnet = ControlNetModel.from_pretrained(
        f"{self._base_path_models}{controlnet}",
        torch_dtype=torch.float16 if torch.cuda.is_available() else None,
        use_safeternsors=True).to(self._device)

  def _set_ip_adapter(self, ip_adapter_model):
    ip_adapter, encoder = IPAdapterModels.get(ip_adapter_model)
    match ip_adapter_model:
      case 'ip_ada_f_f':
        self._ip_adapter = IPAdapterFull(self._pipe, self._base_path_models + encoder, self._base_path_models + ip_adapter, self._device, num_tokens=257)
      case 'ip_ada_p':
        self._ip_adapter = IPAdapterPlus(self._pipe, self._base_path_models + encoder, self._base_path_models + ip_adapter, self._device, num_tokens=16)
      case 'ip_ada_p_f':
        self._ip_adapter = IPAdapterPlus(self._pipe, self._base_path_models + encoder, self._base_path_models + ip_adapter, self._device, num_tokens=16)
      case 'ip_ada_light':
        self._ip_adapter = IPAdapter(self._pipe, self._base_path_models + encoder, self._base_path_models + ip_adapter, self._device)
      case 'ip_ada_base':
        self._ip_adapter = IPAdapter(self._pipe, self._base_path_models + encoder, self._base_path_models + ip_adapter, self._device)
      case 'ip_ada_xl':
        self._ip_adapter = IPAdapterXL(self._pipe, self._base_path_models + encoder, self._base_path_models + ip_adapter, self._device)
      case _:
        self._ip_adapter = None

  def _set_vae(self):
    """
    Get the VAE used by the pipeline.
    """
    if self._vae is None:
      self._vae = AutoencoderKL.from_pretrained(
          "stabilityai/sd-vae-ft-mse",
          torch_dtype=torch.float16 if torch.cuda.is_available() else None)

  def _set_scheduler(self, sheduler):
    match sheduler:
      case 'dpm':
        self._pipe.scheduler = DPMSolverMultistepScheduler.from_config(
            self._pipe.scheduler.config,
            algorithm_type="sde-dpmsolver++",
            use_karras_sigmas=True)
      case 'euler':
        self._pipe.scheduler = EulerAncestralDiscreteScheduler.from_config(self._pipe.scheduler.config)
      case 'ddim':
        self._pipe.scheduler = DDIMScheduler(num_train_timesteps=1000, beta_start=0.00085, beta_end=0.012,
          beta_schedule="scaled_linear", clip_sample=False, set_alpha_to_one=False, steps_offset=1)
      case _:
        return

  def _reset_pipe(self):
    if(self._pipe is not None):
      del self._pipe
    if(self._controlnet is not None):
      del self._controlnet
    if(self._ip_adapter is not None):
      del self._ip_adapter
    gc.collect()
    torch.cuda.empty_cache()