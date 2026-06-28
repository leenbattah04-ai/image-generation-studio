# 🎨 Image Generation Studio

A multimodal AI application that converts text descriptions 
into high-quality images using FLUX.1-schnell via Hugging Face.

## Features
- Text-to-image generation
- 3 aspect ratios: 1:1 | 16:9 | 9:16
- 4 style presets: realistic | cyberpunk | minimalist | anime
- Interactive CLI interface

## Setup
```bash
pip install huggingface_hub pillow python-dotenv
```

Add your Hugging Face token to `.env`:

## Run
```bash
python main.py
```

## Built with
- FLUX.1-schnell (Black Forest Labs)
- Hugging Face Inference API
- Python + Pillow