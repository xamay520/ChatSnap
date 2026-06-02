"""导出模块 —— 将识别结果导出为多种格式。"""

import json
from typing import List


def to_text(messages: List[dict], label_left: str = "对方", label_right: str = "我") -> str:
    """导出为纯文本格式。"""
    lines = []
    for msg in messages:
        speaker = label_left if msg["speaker"] == "left" else label_right
        lines.append(f"[{speaker}] {msg['text']}")
    return "\n".join(lines)


def to_json(messages: List[dict], indent: int = 2) -> str:
    """导出为 JSON 格式。"""
    output = []
    for msg in messages:
        output.append({
            "speaker": msg["speaker"],
            "text": msg["text"],
            "confidence": round(msg["confidence"], 4),
        })
    return json.dumps(output, ensure_ascii=False, indent=indent)


def to_markdown(messages: List[dict], label_left: str = "对方", label_right: str = "我") -> str:
    """导出为 Markdown 格式。"""
    lines = ["# 聊天记录", ""]
    for msg in messages:
        speaker = label_left if msg["speaker"] == "left" else label_right
        lines.append(f"**{speaker}**: {msg['text']}")
        lines.append("")
    return "\n".join(lines)


def to_csv(messages: List[dict], label_left: str = "对方", label_right: str = "我") -> str:
    """导出为 CSV 格式。"""
    import csv
    import io
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(["speaker", "text", "confidence"])
    for msg in messages:
        speaker = label_left if msg["speaker"] == "left" else label_right
        writer.writerow([speaker, msg["text"], round(msg["confidence"], 4)])
    return output.getvalue()
