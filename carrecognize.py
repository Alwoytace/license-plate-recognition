import gradio as gr
import numpy as np
import hyperlpr3 as lpr3
from PIL import Image, ImageDraw
import cv2

def recognize_license_plate(image):
    try:
        # 将 PIL.Image 转换为 NumPy 数组
        image_array = np.array(image)

        # 实例化识别对象
        catcher = lpr3.LicensePlateCatcher()

        # 识别车牌
        results = catcher(image_array)

        # 在图像上绘制识别结果
        draw = ImageDraw.Draw(image)
        plate_numbers = []
        for result in results:
            plate_number = result[0]
            bbox = result[2]

            plate_numbers.append(plate_number)
            # 确保 bbox 是一个包含四个点的列表
            if isinstance(bbox, list) and len(bbox) == 8:
                points = [(bbox[i], bbox[i+1]) for i in range(0, len(bbox), 2)]
                draw.polygon(points, outline='red', width=2)
        
        return image, '\n'.join(plate_numbers)
    except Exception as e:
        print("错误信息:", str(e))
        return image, "识别过程中发生错误: " + str(e)

iface = gr.Interface(
    fn=recognize_license_plate,
    inputs=gr.Image(type='pil'),
    outputs=[gr.Image(type='pil'), gr.Textbox()],
    title='车牌识别',
    description='选择一张包含车牌的图片, 点击"识别"按钮进行车牌识别。',
    examples=[
        ['example1.jpg'],
        ['example2.jpg'],
        ['example3.jpg']
    ]
)

iface.launch()
