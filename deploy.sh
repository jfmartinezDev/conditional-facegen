#!/bin/bash

echo "Starting project..."
if [ "$1" == "--build-webapp" ]; then
  echo "Building web app..."
  cd ./app/
  echo "Downloading packages..."
  npm install
  echo "Creating files..."
  npm run build
  cd ..
  echo "Removing old files"
  rm -r ./api/img_gen/frontend/*  
  y
  echo "Deploying new files"
  mv ./app/dist/* ./api/img_gen/frontend/
  echo "Web app deployed"
else
  echo "Web app not updated"
fi
echo "Starting app..."
echo "Preparing environment..."
cd ./api/
poetry env activate
echo "Installing/updating python packages"
poetry install
poetry update
echo "Downloading models..."
poetry run python -m img_gen.downloader
echo "Starting server..."
poetry run uvicorn img_gen.main:app --host 0.0.0.0 --port 8000 --reload
