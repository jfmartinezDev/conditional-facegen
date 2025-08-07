from huggingface_hub import snapshot_download
from img_gen.static.models import StableDiffusionModels, ControlNetModels

import os

def download_diffusion_models():
  for clave, valor in StableDiffusionModels.items():
    if os.path.isdir(f"./img_gen/models/{clave}") == False:
      snapshot_download(
        repo_id=valor[0],
        allow_patterns=["*.safetensors", "*.json", "*.yaml", "*.pt", "tokenizer*/*", "tokenizer.json", "tokenizer.model"],
        local_dir=f"./img_gen/models/{clave}"
      )
    else:
      print(f"Skiping {clave}")

def download_controlnet_models():
  for clave, valor in ControlNetModels.items():
    if os.path.isdir(f"./img_gen/models/{clave}") == False:
      snapshot_download(
        repo_id=valor,
        allow_patterns=["*.safetensors", "*.json", "*.yaml", "*.pt", "tokenizer*/*", "tokenizer.json", "tokenizer.model"],
        local_dir=f"./img_gen/models/{clave}"
      )
    else:
      print(f"Skiping {clave}")

def download_ip_adapter_models():
  if os.path.isdir(f"./img_gen/models/ip_adapter") == False:
    snapshot_download(
      repo_id="h94/IP-Adapter",
      local_dir="./img_gen/models/ip_adapter",
      local_dir_use_symlinks=False
    )
  else:
    print("Skiping ip-adapter")

download_diffusion_models()
download_controlnet_models()
download_ip_adapter_models()