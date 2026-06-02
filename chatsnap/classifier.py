"""消息分类器 —— 根据文字区域位置区分聊天双方。"""

from typing import List, Tuple


def classify_messages(
    ocr_results: List[dict],
    image_width: int,
    mode: str = "auto",
) -> List[dict]:
    """
    将 OCR 结果按左右位置分类为聊天双方。

    Args:
        ocr_results: OCR 识别结果列表
        image_width: 图片宽度（像素）
        mode: 分类模式
            - "auto": 自动检测分界线（默认）
            - "center": 以图片中线为界
            - "kmeans": 用 K-means 聚类 x 坐标

    Returns:
        [
            {
                "text": "消息内容",
                "speaker": "left" | "right",
                "bbox": [[x1,y1], ...],
                "confidence": 0.95,
                "center_y": 123  # 文字区域中心的 y 坐标（用于排序）
            },
            ...
        ]
    """
    if not ocr_results:
        return []

    messages = []
    for item in ocr_results:
        bbox = item["bbox"]
        # 计算区域中心点
        xs = [p[0] for p in bbox]
        ys = [p[1] for p in bbox]
        center_x = sum(xs) / len(xs)
        center_y = sum(ys) / len(ys)

        messages.append({
            "text": item["text"],
            "bbox": bbox,
            "confidence": item["confidence"],
            "center_x": center_x,
            "center_y": center_y,
        })

    # 确定分界线
    if mode == "center":
        threshold = image_width / 2
    elif mode == "kmeans":
        threshold = _kmeans_threshold(messages)
    else:  # auto
        threshold = _auto_threshold(messages, image_width)

    # 分类
    for msg in messages:
        msg["speaker"] = "left" if msg["center_x"] < threshold else "right"

    # 按 y 坐标从上到下排序
    messages.sort(key=lambda m: m["center_y"])

    return messages


def _auto_threshold(messages: List[dict], image_width: int) -> float:
    """自动检测左右分界线。"""
    if len(messages) < 2:
        return image_width / 2

    xs = sorted([m["center_x"] for m in messages])
    # 找 x 坐标最大的间隙作为分界线
    max_gap = 0
    threshold = image_width / 2
    for i in range(len(xs) - 1):
        gap = xs[i + 1] - xs[i]
        if gap > max_gap:
            max_gap = gap
            threshold = (xs[i] + xs[i + 1]) / 2

    return threshold


def _kmeans_threshold(messages: List[dict]) -> float:
    """使用 K-means (k=2) 聚类 x 坐标。"""
    from sklearn.cluster import KMeans
    xs = [[m["center_x"]] for m in messages]
    kmeans = KMeans(n_clusters=2, n_init=10, random_state=42)
    labels = kmeans.fit_predict(xs)
    centers = kmeans.cluster_centers_.flatten()
    return sum(centers) / 2
