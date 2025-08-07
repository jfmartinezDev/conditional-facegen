"""
Environment verification script
TFM R40 – Conditional generation of facial variations
"""

import torch
import diffusers
import transformers
import cv2
import numpy as np

print("torch version:", torch.__version__)
print("diffusers version:", diffusers.__version__)
print("transformers version:", transformers.__version__)
print("OpenCV version:", cv2.__version__)
print("numpy version:", np.__version__)

if torch.cuda.is_available():
    print("GPU available:", torch.cuda.get_device_name(0))
else:
    print("GPU not available. CPU will be used.")
