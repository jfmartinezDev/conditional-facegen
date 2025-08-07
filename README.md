# TFM R40 – Conditional Generation of Facial Variations

This repository contains the technical development of the Master's Thesis in Artificial Intelligence at UNIR, proposed by the company SOPRA STERIA: Challenge 40 (TFM 1), which focuses on the conditional generation of visual variations of synthetic human faces from a base image.

## Project Structure

* /data/
* /notebooks/
* /scripts/
* /models/
* /results/
* /docs/

Run FastAPI server:
fastapi dev main.py

This project uses this requirement file:

Python 3.11.9

Install Poetry

Ejecutar en VM
poetry run python -m img_gen.downloader
poetry run uvicorn img_gen.main:app --reload #Test
poetry run uvicorn img_gen.main:app --host 0.0.0.0 --port 8000 --reload

curl -sSL https://install.python-poetry.org | python3 -
entra al proyecto y ejecuta: poetry init
poetry shell o poetry env activate para entrar al entorno virtual

poetry install
poetry update
poetry run uvicorn main:app --reload

http://127.0.0.1:8000
http://127.0.0.1:8000/docs

 curl https://pyenv.run | bash

gcloud compute disks create models-disk --size=200GB --zone=us-west2-b --type=pd-ssd

gcloud compute instances create model-downloader-vm \
  --zone=us-west2-b \
  --machine-type=e2-medium \
  --boot-disk-size=200GB \
  --image-family=debian-11 \
  --image-project=debian-cloud \
  --scopes=default \
  --tags=sd-vm \
  --disk=name=sd-models-disk,device-name=sd-models-disk,mode=rw,boot=no,auto-delete=no

gcloud compute instances create sd-inference-vm \
  --zone=us-west2-b \
  --machine-type=n1-standard-8 \
  --accelerator=type=NVIDIA_L4,count=1 \
  --maintenance-policy=TERMINATE \
  --boot-disk-size=50GB \
  --image-family=common-cu124-ubuntu-2204 \
  --image-project=deeplearning-platform-release \
  --metadata=install-nvidia-driver=True \
  --disk=name=sd-models-disk,device-name=sd-models-disk,mode=rw,boot=no,auto-delete=no

gcloud compute instances create vm-gpu-app \
  --zone=us-central1-a \
  --machine-type=n1-standard-8 \
  --accelerator=type=nvidia-tesla-t4,count=1 \
  --maintenance-policy=TERMINATE \
  --restart-on-failure \
  --image-family=common-cu124-ubuntu-2204 \
  --image-project=deeplearning-platform-release \
  --boot-disk-size=50GB \
  --metadata startup-script='#!/bin/bash
    mkdir /mnt/modelos
    mount /dev/sdb /mnt/modelos
    echo "Servidor GPU listo"' \
  --create-disk=mode=ro,name=modelo-disco,boot=no,auto-delete=no


  chmod +x deploy.sh