#!/bin/bash
set -e
sudo apt-get install -y -qq ffmpeg libsndfile1 >/dev/null
pip install -q torch==2.8.0 torchaudio==2.8.0 --index-url https://download.pytorch.org/whl/cpu
pip install -q voxcpm soundfile faster-whisper librosa
