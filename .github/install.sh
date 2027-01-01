#!/bin/bash
# what a fresh machine needs. Every step may be tried three times: now and then a download hangs for ever
set -e
t3() { for i in 1 2 3; do timeout "$1" "${@:2}" && return 0; echo "again: ${*:2:3}"; sleep 5; done; return 1; }
t3 150 sudo apt-get update -qq
t3 300 sudo apt-get install -y -qq libxi6 libxxf86vm1 libxfixes3 libxkbcommon0 libgl1 libsm6 libxrender1 libegl1 libegl-mesa0 libgl1-mesa-dri libglx-mesa0 ffmpeg libcairo2-dev pkg-config libraqm0 >/dev/null
t3 400 pip install -q bpy==5.0.1 numpy pillow scipy pycairo soundfile moderngl opencv-python-headless
mkdir -p ~/.fonts; cp engine/fonts/* ~/.fonts/; fc-cache -f
