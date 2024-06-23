# 车牌识别

## 介绍

本项目基于开源项目 HyperLPR3，使用 Gradio 实现了一个简单的交互界面。基本流程为：

1. 选择图片
2. 点击识别
3. 在原图中框选中车牌位置
4. 输出识别的车牌结果

## 软件架构

本项目的主要架构如下：

- **HyperLPR3**：用于车牌识别的核心库。
- **Gradio**：用于创建交互界面。
- **OpenCV**：用于图像处理。
- **Pillow**：用于图像处理和操作。

## 安装教程

1. 克隆仓库：
    ```sh
    git clone https://gitee.com/your-username/license-plate-recognition.git
    cd license-plate-recognition
    ```

2. 创建并激活虚拟环境：
    - **Windows**：
      ```sh
      python -m venv myenv
      myenv\Scripts\activate
      ```
    - **macOS/Linux**：
      ```sh
      python3 -m venv myenv
      source myenv/bin/activate
      ```

3. 安装依赖：
    ```sh
    pip install -r requirements.txt
    ```

## 使用说明

1. 激活虚拟环境：
    - **Windows**：
      ```sh
      myenv\Scripts\activate
      ```
    - **macOS/Linux**：
      ```sh
      source myenv/bin/activate
      ```

2. 运行项目：
    ```sh
    python app.py
    ```

3. 打开浏览器，访问本地服务器，选择图片并点击识别。

4. 下载并安装中文字体：
   [中文字体下载链接](https://github.com/szad670401/HyperLPR/blob/master/resource/font/platech.ttf?raw=true)

## 参与贡献

欢迎任何形式的贡献！请遵循以下步骤：

1. Fork 本仓库
2. 新建 Feat_xxx 分支
3. 提交代码
4. 新建 Pull Request

## 特技

- 使用 `Readme_XXX.md` 来支持不同的语言，例如 `Readme_en.md`, `Readme_zh.md`。
- Gitee 官方博客 [blog.gitee.com](https://blog.gitee.com)。
- 你可以在 [Gitee Explore](https://gitee.com/explore) 了解 Gitee 上的优秀开源项目。
- GVP 全称是 Gitee 最有价值开源项目，是综合评定出的优秀开源项目。
- Gitee 官方提供的使用手册 [https://gitee.com/help](https://gitee.com/help)。
- Gitee 封面人物是一档用来展示 Gitee 会员风采的栏目 [https://gitee.com/gitee-stars/](https://gitee.com/gitee-stars/)。

## 当前依赖包和版本

以下是当前虚拟环境中已安装的包和相应的版本号：

```txt
aiofiles==23.2.1
altair==5.3.0
annotated-types==0.7.0
anyio==4.4.0
attrs==23.2.0
certifi==2024.6.2
charset-normalizer==3.3.2
click==8.1.7
colorama==0.4.6
coloredlogs==15.0.1
contourpy==1.2.1
cycler==0.12.1
dnspython==2.6.1
email_validator==2.2.0
fastapi==0.111.0
fastapi-cli==0.0.4
ffmpy==0.3.2
filelock==3.15.4
flatbuffers==24.3.25
fonttools==4.53.0
fsspec==2024.6.0
gradio==4.36.1
gradio_client==1.0.1
h11==0.14.0
httpcore==1.0.5
httptools==0.6.1
httpx==0.27.0
huggingface-hub==0.23.4
humanfriendly==10.0
hyperlpr3==0.1.3
idna==3.7
importlib_resources==6.4.0
Jinja2==3.1.4
jsonschema==4.22.0
jsonschema-specifications==2023.12.1
kiwisolver==1.4.5
loguru==0.7.2
markdown-it-py==3.0.0
MarkupSafe==2.1.5
matplotlib==3.9.0
mdurl==0.1.2
mpmath==1.3.0
numpy==2.0.0
onnxruntime==1.18.0
opencv-python==4.10.0.84
orjson==3.10.5
packaging==24.1
pandas==2.2.2
pillow==10.3.0
protobuf==5.27.1
pydantic==2.7.4
pydantic_core==2.18.4
pydub==0.25.1
Pygments==2.18.0
pyparsing==3.1.2
pyreadline3==3.4.1
python-dateutil==2.9.0.post0
python-dotenv==1.0.1
python-multipart==0.0.9
pytz==2024.1
PyYAML==6.0.1
referencing==0.35.1
requests==2.32.3
rich==13.7.1
rpds-py==0.18.1
ruff==0.4.10
semantic-version==2.10.0
shellingham==1.5.4
six==1.16.0
sniffio==1.3.1
starlette==0.37.2
sympy==1.12.1
tomlkit==0.12.0
toolz==0.12.1
tqdm==4.66.4
typer==0.12.3
typing_extensions==4.12.2
tzdata==2024.1
ujson==5.10.0
urllib3==2.2.2
uvicorn==0.30.1
watchfiles==0.22.0
websockets==11.0.3
win32-setctime==1.1.0
