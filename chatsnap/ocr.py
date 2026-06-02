"""OCR 识别模块 —— 支持 EasyOCR / PaddleOCR 双引擎。"""

from typing import List, Tuple
import numpy as np


class OCREngine:
    """OCR 引擎抽象，支持多种后端。"""

    def __init__(self, backend: str = "easyocr", lang: list = None):
        if lang is None:
            lang = ["ch_sim", "en"]
        self.backend = backend
        self.lang = lang
        self._engine = None
        self._init_engine()

    def _init_engine(self):
        if self.backend == "easyocr":
            import easyocr
            self._engine = easyocr.Reader(self.lang, gpu=True)
        elif self.backend == "paddleocr":
            from paddleocr import PaddleOCR
            self._engine = PaddleOCR(use_angle_cls=True, lang="ch")
        else:
            raise ValueError(f"Unsupported backend: {self.backend}")

    def recognize(self, image: np.ndarray) -> List[dict]:
        """
        识别图片中的文字区域。

        Args:
            image: numpy 数组 (H, W, 3) RGB 格式

        Returns:
            [
                {
                    "bbox": [[x1,y1],[x2,y2],[x3,y3],[x4,y4]],  # 四个角点
                    "text": "识别文字",
                    "confidence": 0.95
                },
                ...
            ]
        """
        if self.backend == "easyocr":
            return self._recognize_easyocr(image)
        elif self.backend == "paddleocr":
            return self._recognize_paddleocr(image)

    def _recognize_easyocr(self, image: np.ndarray) -> List[dict]:
        results = self._engine.readtext(image)
        return [
            {
                "bbox": [[int(p) for p in pt] for pt in bbox],
                "text": text,
                "confidence": confidence,
            }
            for bbox, text, confidence in results
        ]

    def _recognize_paddleocr(self, image: np.ndarray) -> List[dict]:
        results = self._engine.ocr(image, cls=True)
        if not results or not results[0]:
            return []
        return [
            {
                "bbox": [[int(p[0]), int(p[1])] for p in bbox],
                "text": text,
                "confidence": confidence,
            }
            for bbox, text, confidence in results[0]
        ]
