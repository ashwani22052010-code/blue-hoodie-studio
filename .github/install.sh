#!/bin/bash
# what a fresh machine needs
set -e
sudo apt-get update -qq
sudo apt-get install -y -qq libxi6 libxxf86vm1 libxfixes3 libxkbcommon0 libgl1 libsm6 libxrender1 libegl1 libegl-mesa0 libgl1-mesa-dri libglx-mesa0 ffmpeg libcairo2-dev pkg-config libraqm0 >/dev/null
pip install -q bpy==5.0.1 numpy pillow scipy pycairo soundfile moderngl opencv-python-headless
mkdir -p ~/.fonts; cp engine/fonts/* ~/.fonts/; fc-cache -f
