"""主流水线 —— 串联 OCR → 分类 → 导出全流程。"""

import cv2
import numpy as np
from pathlib import Path
from typing import Optional

from .ocr import OCREngine
from .classifier import classify_messages
from .exporter import to_text, to_json, to_markdown, to_csv


def process(
    image_path: str,
    ocr_backend: str = "easyocr",
    classify_mode: str = "auto",
    label_left: str = "对方",
    label_right: str = "我",
    output_format: str = "text",
    output_path: Optional[str] = None,
) -> str:
    """
    一键处理聊天长截图。

    Args:
        image_path: 截图文件路径
        ocr_backend: OCR 引擎 ("easyocr" 或 "paddleocr")
        classify_mode: 左右分类模式 ("auto" / "center" / "kmeans")
        label_left: 左侧说话人标签
        label_right: 右侧说话人标签
        output_format: 输出格式 ("text" / "json" / "markdown" / "csv")
        output_path: 输出文件路径（可选，不传则返回字符串）

    Returns:
        识别结果字符串
    """
    # 读取图片
    image = cv2.imread(image_path)
    if image is None:
        raise FileNotFoundError(f"无法读取图片: {image_path}")
    image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

    height, width = image.shape[:2]

    # OCR 识别
    engine = OCREngine(backend=ocr_backend)
    ocr_results = engine.recognize(image)

    if not ocr_results:
        return "未识别到任何文字。"

    # 左右分类
    messages = classify_messages(ocr_results, image_width=width, mode=classify_mode)

    # 导出
    exporters = {
        "text": to_text,
        "json": to_json,
        "markdown": to_markdown,
        "csv": to_csv,
    }

    if output_format not in exporters:
        raise ValueError(f"不支持的输出格式: {output_format}，可选: {list(exporters.keys())}")

    result = exporters[output_format](messages, label_left=label_left, label_right=label_right)

    # 写入文件
    if output_path:
        Path(output_path).write_text(result, encoding="utf-8")

    return result
