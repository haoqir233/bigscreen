#!/usr/bin/env python3
from PIL import Image, ImageDraw, ImageFont
import os

# 图片路径
input_path = "/Users/huqirui/code_Repository/haoqir233.github.io-bigscreen/img/threebg.2e866cd0.png"
output_path = "/Users/huqirui/code_Repository/haoqir233.github.io-bigscreen/img/threebg.2e866cd0_watermarked.png"

# 打开图片
img = Image.open(input_path).convert("RGBA")
width, height = img.size

# 创建一个透明图层用于绘制水印
watermark = Image.new("RGBA", img.size, (255, 255, 255, 0))
draw = ImageDraw.Draw(watermark)

# 尝试使用系统字体，如果没有则使用默认字体
try:
    # macOS 系统字体
    font = ImageFont.truetype("/System/Library/Fonts/PingFang.ttc", 120)
except:
    try:
        # Linux 系统字体
        font = ImageFont.truetype("/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc", 120)
    except:
        # 使用默认字体
        font = ImageFont.load_default()

# 水印文字
text = "不方便展示"

# 获取文字尺寸
bbox = draw.textbbox((0, 0), text, font=font)
text_width = bbox[2] - bbox[0]
text_height = bbox[3] - bbox[1]

# 计算居中位置
x = (width - text_width) // 2
y = (height - text_height) // 2

# 绘制半透明文字（白色文字，50%透明度）
draw.text((x, y), text, font=font, fill=(255, 255, 255, 128))

# 合并图层
result = Image.alpha_composite(img, watermark)

# 保存结果
result.save(output_path)
print(f"水印已添加，保存至: {output_path}")
