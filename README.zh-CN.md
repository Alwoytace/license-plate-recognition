# 中文车牌识别 🚗

**[English](README.md) | 简体中文**

> 一个基于 [HyperLPR3](https://github.com/szad670401/HyperLPR) 的**中文车牌识别**小应用，用 Gradio 做界面。给它一张照片，它会框出每块车牌、在上方写出车牌号，并列出所有车牌号及置信度。

## 功能

- 🔍 **检测 + 识别**：使用 HyperLPR3（高精度检测模式）
- 🟥 **结果标注**：用红框标出车牌，并在上方写出车牌号
- 📋 **文字结果**：每行一个车牌号，附带置信度
- 📷 **图片输入**：上传图片、从剪贴板粘贴，或用摄像头拍照
- 🖼️ **内置示例**：`examples/` 里有三张示例图，一键试用

## 快速开始

```bash
git clone https://github.com/Alwoytace/license-plate-recognition.git
cd license-plate-recognition

python -m venv venv
venv\Scripts\activate          # Windows
# source venv/bin/activate     # macOS / Linux

pip install -r requirements.txt
python carrecognize.py
```

在浏览器打开控制台显示的本地地址（默认 `http://127.0.0.1:7860`），选择图片后提交即可。

### 标注用的中文字体

车牌号里有汉字，要在图片上写出车牌号需要中文字体。下载 [platech.ttf](https://github.com/szad670401/HyperLPR/blob/master/resource/font/platech.ttf?raw=true)，保存到 `D:/字体/platech.ttf`，或者把 `carrecognize.py` 中的 `font_path` 改成你保存的位置。没有这个字体程序也能运行，只是图片上的车牌号可能显示不正常（文字结果不受影响）。

## 项目结构

```
├── carrecognize.py     # Gradio 应用：HyperLPR3 识别 + 结果绘制
├── examples/           # 示例图片
└── requirements.txt
```

## 使用的开源项目

[HyperLPR3](https://github.com/szad670401/HyperLPR) · [Gradio](https://gradio.app) · OpenCV · Pillow
