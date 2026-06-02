# ChatSnap - 聊天长截图智能识别工具

[![Python](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

一键将微信/QQ/钉钉等聊天长截图转换为结构化的文字记录，**自动区分左右双方**。

## 效果预览

| 输入（截图） | 输出（文字） |
|-------------|-------------|
| 聊天长截图 PNG | `[对方] 在吗？`<br>`[我] 在的，什么事？`<br>`[对方] 明天开会别忘了` |

## 核心特性

- **智能 OCR**：基于 EasyOCR，支持中英文混合识别，离线可用
- **自动分左右**：根据文字气泡位置自动区分聊天双方，无需手动标注
- **多格式导出**：支持纯文本 / JSON / Markdown / CSV 四种输出
- **即装即用**：一行命令完成安装，一行代码完成识别

## 快速开始

### 安装

```bash
pip install -r requirements.txt
```

如需使用 PaddleOCR 引擎（识别精度更高）：

```bash
pip install -r requirements.txt paddleocr paddlepaddle
```

### 使用

```python
from chatsnap.pipline import process

result = process(
    image_path="your_screenshot.png",
    ocr_backend="easyocr",      # OCR 引擎: easyocr / paddleocr
    classify_mode="auto",        # 左右分类: auto / center / kmeans
    label_left="对方",
    label_right="我",
    output_format="text",        # 输出格式: text / json / markdown / csv
    output_path="result.txt",    # 可选，保存到文件
)

print(result)
```

### 命令行使用

```bash
python -c "from chatsnap.pipline import process; print(process('screenshot.png'))"
```

## 工作原理

```
截图输入 → EasyOCR/PaddleOCR 文字识别 → 位置聚类左右分类 → 格式化导出
```

1. **OCR 识别**：逐行检测所有文字区域，获取精确坐标和内容
2. **左右分类**：通过文字气泡的 x 坐标自动聚类，区分聊天双方（支持 auto/center/kmeans 三种模式）
3. **格式化输出**：按 y 坐标排序后，导出为指定格式

## 适用场景

- 微信/QQ 聊天记录归档
- 聊天记录转文字存档
- 聊天数据分析预处理
- 客服对话记录整理

## 项目结构

```
ChatSnap/
├── chatsnap/
│   ├── __init__.py      # 包初始化
│   ├── ocr.py           # OCR 识别引擎（EasyOCR/PaddleOCR）
│   ├── classifier.py    # 左右分类器（auto/center/kmeans）
│   ├── exporter.py      # 导出器（text/json/markdown/csv）
│   └── pipline.py       # 主流水线
├── examples/
│   └── example.py       # 使用示例
├── requirements.txt
├── setup.py
├── LICENSE
└── README.md
```

## 依赖

| 依赖 | 用途 | 必需 |
|------|------|------|
| EasyOCR | OCR 文字识别 | 是 |
| OpenCV | 图像读取与处理 | 是 |
| PaddleOCR | 可选 OCR 引擎（精度更高） | 否 |

## License

MIT © ChatSnap Contributors
