StableDiffusionModels = {
    'sd_v15': ('runwayml/stable-diffusion-v1-5', 'sd'),
    'sd_v14': ('CompVis/stable-diffusion-v1-4', 'sd'),
    'sd_dreamlikev20': ('dreamlike-art/dreamlike-photoreal-2.0', 'sd'),
    'sd_openjourney': ('prompthero/openjourney', 'sd'),
    'sd_xlbase1': ('stabilityai/stable-diffusion-xl-base-1.0', 'sdxl'),
    'sd_xl_realisticvision_api': ('stablediffusionapi/realistic-vision-v51', 'sd'),
    'sd_xl_realisticvision': ('SG161222/Realistic_Vision_V5.1_noVAE', 'sd'),
    'sd_epicrealismxl': ('glides/epicrealismxl', 'sdxl')
}

ControlNetModels = {
    'cn_canny': 'lllyasviel/sd-controlnet-canny',
    'cn_openpose': 'lllyasviel/sd-controlnet-openpose',
    'cn_depth': 'lllyasviel/sd-controlnet-depth',
    'cn_normal': 'lllyasviel/sd-controlnet-normal',
    'cn_seg_sem': 'lllyasviel/sd-controlnet-seg',
    'cn_scribble': 'lllyasviel/sd-controlnet-scribble',
    'cn_soft': 'lllyasviel/control_v11p_sd15_softedge',
    'cn_lineart': 'lllyasviel/control_v11p_sd15_lineart',
    'cn_ml': 'lllyasviel/sd-controlnet-mlsd',
    'cn_xl_canny': 'diffusers/controlnet-canny-sdxl-1.0',
    'cn_xl_openpose': 'thibaud/controlnet-openpose-sdxl-1.0',
    'cn_xl_depth': 'diffusers/controlnet-depth-sdxl-1.0',
    'cn_xl_scribble': 'xinsir/controlnet-scribble-sdxl-1.0'
}

IPAdapterModels = {
    'ip_ada_base': ('ip_adapter/models/ip-adapter_sd15.bin', 'ip_adapter/models/image_encoder/'),
    'ip_ada_light': ('ip_adapter/models/ip-adapter_sd15_light.bin', 'ip_adapter/models/image_encoder/'),
    'ip_ada_p': ('ip_adapter/models/ip-adapter-plus_sd15.bin', 'ip_adapter/models/image_encoder/'),
    'ip_ada_f_f': ('ip_adapter/models/ip-adapter-full-face_sd15.bin', 'ip_adapter/models/image_encoder/'),
    'ip_ada_p_f': ('ip_adapter/models/ip-adapter-plus-face_sd15.bin', 'ip_adapter/models/image_encoder/'),
    'ip_ada_xl': ('ip_adapter/sdxl_models/ip-adapter_sdxl.bin', 'ip_adapter/sdxl_models/image_encoder/')
}