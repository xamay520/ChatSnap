from setuptools import setup, find_packages

with open("README.md", encoding="utf-8") as f:
    long_description = f.read()

setup(
    name="chatsnap",
    version="0.1.0",
    description="聊天长截图智能识别工具 —— OCR + 左右分类，一键导出结构化聊天记录",
    long_description=long_description,
    long_description_content_type="text/markdown",
    author="ChatSnap Contributors",
    url="https://github.com/yourusername/ChatSnap",
    packages=find_packages(),
    install_requires=[
        "easyocr>=1.7.0",
        "opencv-python>=4.8.0",
        "numpy>=1.24.0",
    ],
    extras_require={
        "paddleocr": ["paddleocr>=2.7.0", "paddlepaddle>=2.5.0"],
    },
    python_requires=">=3.8",
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Topic :: Multimedia :: Graphics",
        "Topic :: Scientific/Engineering :: Image Recognition",
    ],
)
