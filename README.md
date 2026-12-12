# Chinese Licence-Plate Recognition 🚗

**English | [简体中文](README.zh-CN.md)**

> A small Gradio app for recognising **Chinese licence plates**, built on [HyperLPR3](https://github.com/szad670401/HyperLPR). Give it a photo, and it draws a box around each plate, writes the plate number above it, and lists every number with its confidence score.

## Features

- 🔍 **Detection + recognition** with HyperLPR3 (high-accuracy detection level)
- 🟥 **Annotated output**: each plate is boxed in red with its number drawn above
- 📋 **Text results**: every plate number with a confidence score, one per line
- 📷 **Image input**: upload a picture, paste from the clipboard, or take a snapshot with your webcam
- 🖼️ **Built-in examples**: three sample images in `examples/` to try with one click

## Quick start

```bash
git clone https://github.com/Alwoytace/license-plate-recognition.git
cd license-plate-recognition

python -m venv venv
venv\Scripts\activate          # Windows
# source venv/bin/activate     # macOS / Linux

pip install -r requirements.txt
python carrecognize.py
```

Open the local URL printed in the console (default `http://127.0.0.1:7860`), choose an image and submit.

### Chinese font for the overlay

Plate numbers contain Chinese characters, so drawing them on the image needs a Chinese font. Download [platech.ttf](https://github.com/szad670401/HyperLPR/blob/master/resource/font/platech.ttf?raw=true) and either save it to `D:/字体/platech.ttf` or change `font_path` in `carrecognize.py` to wherever you saved it. Without it the app still works, but the number drawn on the image may not display correctly (the text result is unaffected).

## Project structure

```
├── carrecognize.py     # Gradio app: HyperLPR3 recognition + drawing
├── examples/           # sample images
└── requirements.txt
```

## Built with

[HyperLPR3](https://github.com/szad670401/HyperLPR) · [Gradio](https://gradio.app) · OpenCV · Pillow
