from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os
import math
import random

def get_font():
    if os.name == 'nt':
        return "C:\\Windows\\Fonts\\simhei.ttf"
    elif os.name == 'posix':
        return "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    else:
        return None

styles = {
    "minimal_white": {
        "name": "极简白",
        "bg_primary": "#FFFFFF",
        "bg_secondary": "#F8F9FA",
        "text_primary": "#1A1A1A",
        "text_secondary": "#4A4A4A",
        "accent": "#3B82F6",
        "decoration": "none"
    },
    "soft_cream": {
        "name": "柔奶油",
        "bg_primary": "#FFF8EB",
        "bg_secondary": "#FFEFD5",
        "text_primary": "#5D4E37",
        "text_secondary": "#8B7355",
        "accent": "#D2691E",
        "decoration": "dots"
    },
    "pastel_pink": {
        "name": "柔粉",
        "bg_primary": "#FFF0F5",
        "bg_secondary": "#FFE4E9",
        "text_primary": "#4A2C40",
        "text_secondary": "#7A5266",
        "accent": "#DB7093",
        "decoration": "circles"
    },
    "fresh_mint": {
        "name": "清新薄荷",
        "bg_primary": "#E0FFF0",
        "bg_secondary": "#B8F5D0",
        "text_primary": "#1E4D3C",
        "text_secondary": "#4A7C6E",
        "accent": "#2E8B57",
        "decoration": "waves"
    },
    "sky_blue": {
        "name": "天空蓝",
        "bg_primary": "#E6F3FF",
        "bg_secondary": "#B8D4FF",
        "text_primary": "#1E3A5F",
        "text_secondary": "#4A6F9F",
        "accent": "#4682B4",
        "decoration": "clouds"
    },
    "elegant_purple": {
        "name": "优雅紫",
        "bg_primary": "#F5F0FF",
        "bg_secondary": "#E6D9FF",
        "text_primary": "#3D2C5F",
        "text_secondary": "#6A5A8F",
        "accent": "#8A2BE2",
        "decoration": "stars"
    },
    "warm_orange": {
        "name": "暖橙色",
        "bg_primary": "#FFF5E6",
        "bg_secondary": "#FFE4C4",
        "text_primary": "#5F3D1E",
        "text_secondary": "#8F6A4A",
        "accent": "#FF8C00",
        "decoration": "sunburst"
    },
    "deep_navy": {
        "name": "深邃蓝",
        "bg_primary": "#0A1628",
        "bg_secondary": "#152844",
        "text_primary": "#E8F0FF",
        "text_secondary": "#A8B8D0",
        "accent": "#64B5F6",
        "decoration": "glow"
    },
    "charcoal": {
        "name": "高级灰",
        "bg_primary": "#1A1A1A",
        "bg_secondary": "#2D2D2D",
        "text_primary": "#F0F0F0",
        "text_secondary": "#B0B0B0",
        "accent": "#FFD700",
        "decoration": "grid"
    }
}

layouts = {
    "classic_top": {
        "name": "经典顶部",
        "padding": 120,
        "title_size": 72,
        "content_size": 46,
        "line_spacing": 28,
        "title_content_gap": 50,
        "start_y": 180
    },
    "classic_center": {
        "name": "经典居中",
        "padding": 140,
        "title_size": 68,
        "content_size": 44,
        "line_spacing": 26,
        "title_content_gap": 45,
        "start_y": "center"
    },
    "magazine": {
        "name": "杂志风",
        "padding": 100,
        "title_size": 84,
        "content_size": 42,
        "line_spacing": 24,
        "title_content_gap": 70,
        "start_y": 200
    },
    "minimal_card": {
        "name": "极简卡片",
        "padding": 150,
        "title_size": 60,
        "content_size": 40,
        "line_spacing": 22,
        "title_content_gap": 40,
        "start_y": 220
    },
    "quote_style": {
        "name": "引用式",
        "padding": 160,
        "title_size": 56,
        "content_size": 48,
        "line_spacing": 30,
        "title_content_gap": 35,
        "start_y": 250
    },
    "poster_big": {
        "name": "海报大字",
        "padding": 100,
        "title_size": 96,
        "content_size": 38,
        "line_spacing": 20,
        "title_content_gap": 80,
        "start_y": 180
    },
    "diary_style": {
        "name": "日记风",
        "padding": 130,
        "title_size": 58,
        "content_size": 44,
        "line_spacing": 26,
        "title_content_gap": 45,
        "start_y": 200
    },
    "studio_portrait": {
        "name": "工作室",
        "padding": 140,
        "title_size": 64,
        "content_size": 42,
        "line_spacing": 24,
        "title_content_gap": 55,
        "start_y": 210
    }
}

def hex_to_rgb(hex_color):
    hex_color = hex_color.lstrip('#')
    return tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))

def create_background(width, height, style):
    style_config = styles[style]
    primary = hex_to_rgb(style_config["bg_primary"])
    secondary = hex_to_rgb(style_config["bg_secondary"])
    
    img = Image.new("RGB", (width, height), primary)
    draw = ImageDraw.Draw(img)
    
    for y in range(height):
        alpha = y / height
        r = int(primary[0] * (1 - alpha) + secondary[0] * alpha)
        g = int(primary[1] * (1 - alpha) + secondary[1] * alpha)
        b = int(primary[2] * (1 - alpha) + secondary[2] * alpha)
        draw.line([(0, y), (width, y)], fill=(r, g, b))
    
    return img

def draw_decoration_elements(draw, width, height, style):
    style_config = styles[style]
    decoration = style_config["decoration"]
    accent = hex_to_rgb(style_config["accent"])
    
    if decoration == "dots":
        for i in range(15):
            x = 80 + i * 70
            y = height - 120
            size = random.randint(4, 10)
            draw.ellipse([x - size, y - size, x + size, y + size], fill=accent)
    elif decoration == "circles":
        for i in range(8):
            x = 120 + i * 120
            y = 130
            size = 8 + i * 2
            draw.ellipse([x - size, y - size, x + size, y + size], outline=accent, width=2)
    elif decoration == "waves":
        points = []
        for x in range(0, width + 1, 8):
            y = 110 + int(math.sin(x / 80) * 25)
            points.append((x, y))
        if len(points) >= 2:
            draw.line(points, fill=accent, width=3)
    elif decoration == "clouds":
        for i in range(3):
            x = 150 + i * 400
            y = 100
            draw.ellipse([x - 30, y - 20, x + 30, y + 20], fill=accent)
            draw.ellipse([x - 50, y - 10, x, y + 15], fill=accent)
            draw.ellipse([x, y - 15, x + 50, y + 10], fill=accent)
    elif decoration == "stars":
        for i in range(12):
            x = random.randint(80, width - 80)
            y = random.randint(80, 200)
            size = random.randint(3, 6)
            draw.ellipse([x - size, y - size, x + size, y + size], fill=accent)
    elif decoration == "sunburst":
        center_x, center_y = width // 2, 80
        for i in range(12):
            angle = i * 30 * math.pi / 180
            x1 = center_x + int(math.cos(angle) * 40)
            y1 = center_y + int(math.sin(angle) * 40)
            x2 = center_x + int(math.cos(angle) * 80)
            y2 = center_y + int(math.sin(angle) * 80)
            draw.line([(x1, y1), (x2, y2)], fill=accent, width=3)
    elif decoration == "glow":
        for i in range(5):
            x = 150 + i * 200
            y = 100
            draw.ellipse([x - 20, y - 20, x + 20, y + 20], fill=accent)
    elif decoration == "grid":
        for i in range(0, width, 60):
            draw.line([(i, 80), (i, 160)], fill=accent, width=1)
        for i in range(80, 170, 40):
            draw.line([(80, i), (width - 80, i)], fill=accent, width=1)

def get_text_width(text, font):
    try:
        bbox = font.getbbox(text)
        return bbox[2] - bbox[0] if bbox else 0
    except:
        return len(text) * font.size // 2

def wrap_text_improved(text, font, max_width):
    lines = []
    words = []
    current_word = ""
    
    for char in text:
        current_word += char
        if char in ['，', '。', '！', '？', '、', '；', '：', ',', '.', '!', '?', ' ', '\n']:
            if current_word.strip():
                words.append(current_word)
            current_word = ""
    
    if current_word.strip():
        words.append(current_word)
    
    current_line = ""
    for word in words:
        test_line = current_line + word
        width = get_text_width(test_line, font)
        
        if width > max_width:
            if current_line:
                lines.append(current_line.rstrip())
                current_line = word
            else:
                for char in word:
                    test_char = current_line + char
                    if get_text_width(test_char, font) > max_width:
                        if current_line:
                            lines.append(current_line.rstrip())
                        current_line = char
                    else:
                        current_line = test_char
        else:
            current_line = test_line
    
    if current_line:
        lines.append(current_line.rstrip())
    
    return lines

def extract_title_and_content(text):
    text = text.strip()
    if "：" in text:
        parts = text.split("：", 1)
        return parts[0].strip(), parts[1].strip()
    elif ":" in text:
        parts = text.split(":", 1)
        return parts[0].strip(), parts[1].strip()
    else:
        if len(text) > 25:
            return text[:25] + "...", text
        else:
            return "", text

def generate_image(text, style, index, total, layout="classic_top"):
    width, height = 1080, 1440
    
    img = create_background(width, height, style)
    draw = ImageDraw.Draw(img)
    
    style_config = styles[style]
    layout_config = layouts[layout]
    
    font_path = get_font()
    if font_path and os.path.exists(font_path):
        title_font = ImageFont.truetype(font_path, layout_config["title_size"])
        content_font = ImageFont.truetype(font_path, layout_config["content_size"])
        small_font = ImageFont.truetype(font_path, 36)
    else:
        title_font = ImageFont.load_default()
        content_font = ImageFont.load_default()
        small_font = ImageFont.load_default()
    
    draw_decoration_elements(draw, width, height, style)
    
    title, content = extract_title_and_content(text)
    
    padding = layout_config["padding"]
    text_width = width - 2 * padding
    
    title_lines = []
    if title:
        title_lines = wrap_text_improved(title, title_font, text_width)
    
    content_lines = wrap_text_improved(content, content_font, text_width)
    
    title_color = hex_to_rgb(style_config["text_primary"])
    content_color = hex_to_rgb(style_config["text_secondary"])
    accent_color = hex_to_rgb(style_config["accent"])
    
    line_height_title = layout_config["title_size"] + 6
    line_height_content = layout_config["content_size"] + 8
    
    total_title_height = len(title_lines) * line_height_title if title_lines else 0
    total_content_height = len(content_lines) * line_height_content
    total_gap = layout_config["title_content_gap"] if title_lines else 0
    
    total_text_height = total_title_height + total_gap + total_content_height
    
    if layout_config["start_y"] == "center":
        current_y = (height - total_text_height) // 2
    else:
        current_y = layout_config["start_y"]
    
    for line in title_lines:
        draw.text((padding, current_y), line, fill=title_color, font=title_font)
        current_y += line_height_title
    
    if title_lines:
        current_y += layout_config["title_content_gap"]
    
    for line in content_lines:
        draw.text((padding, current_y), line, fill=content_color, font=content_font)
        current_y += line_height_content + layout_config["line_spacing"]
    
    page_text = f"{index}/{total}"
    page_width = get_text_width(page_text, small_font)
    draw.text((width - padding - page_width, height - padding - 50), 
              page_text, fill=accent_color, font=small_font)
    
    return img

def generate_images(texts, style, layout="classic_top"):
    images = []
    total = len(texts)
    
    for i, text in enumerate(texts, 1):
        img = generate_image(text, style, i, total, layout)
        images.append(img)
    
    return images
