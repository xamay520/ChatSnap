"""
ChatSnap 使用示例

运行前请确保已安装依赖：pip install -r requirements.txt
"""

from chatsnap.pipline import process

# 示例：识别微信聊天长截图
result = process(
    image_path="your_screenshot.png",   # 替换为你的截图路径
    ocr_backend="easyocr",               # OCR 引擎
    classify_mode="auto",                # 自动检测左右分界线
    label_left="对方",                   # 左侧说话人
    label_right="我",                    # 右侧说话人
    output_format="text",                # 输出格式: text/json/markdown/csv
)

print(result)
