from PIL import Image, ImageDraw, ImageFont
import os
import json
from datetime import datetime

def generate_final_art(user_data_path, output_path="static/final/portrait.png"):
    # Читаем данные
    if not os.path.exists(user_data_path):
        return None

    with open(user_data_path, "r", encoding="utf-8") as f:
        entries = json.load(f)

    # Параметры
    W, H = 1080, 1080
    img = Image.new("RGB", (W, H), "white")
    draw = ImageDraw.Draw(img, "RGBA")

    # Цвета
    red = (139, 0, 0, 100)
    gray = (100, 100, 100, 80)

    # Текст: первые буквы записей
    text_snippets = [entry["text"][:10] for entry in entries if entry["text"].strip()]
    locations = [(i*30 % W, i*40 % H) for i in range(len(text_snippets))]

    for i, (txt, pos) in enumerate(zip(text_snippets, locations)):
        angle = i * 17
        color = red if i % 3 == 0 else gray
        draw.text(pos, txt, fill=color, font=None)

    # Линии — как щупальца
    for i in range(0, W, 60):
        draw.line([(i, 0), (i//2, H)], fill=(*red[:3], 50), width=2)

    # Круг — как лицо
    bbox = [W//2 - 200, H//2 - 200, W//2 + 200, H//2 + 200]
    draw.ellipse(bbox, outline=red, width=3)

    # Подпись
    draw.text((W//2 - 100, H - 50), "Ты был слышен.", fill=(50, 50, 50), font=None)

    img.save(output_path)
    return output_path