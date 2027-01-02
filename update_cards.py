from PIL import Image, ImageDraw, ImageFont

def build_card(output_path):
    # 1. Base 430x300 transparent canvas
    card = Image.new("RGBA", (430, 300), (0, 0, 0, 0))
    draw = ImageDraw.Draw(card)

    # 2. Rounded card background (#1e2b39)
    draw.rounded_rectangle([0, 0, 429, 299], radius=16, fill="#1e2b39")

    # 3. Footer background (#16212c) clipped to bottom rounded corners
    footer_mask = Image.new("L", (430, 300), 0)
    ImageDraw.Draw(footer_mask).rounded_rectangle([0, 0, 429, 299], radius=16, fill=255)
    footer_layer = Image.new("RGBA", (430, 300), (0, 0, 0, 0))
    ImageDraw.Draw(footer_layer).rectangle([0, 230, 430, 300], fill="#16212c")
    card.paste(footer_layer, (0, 0), footer_mask)

    # 4. Paste assets/text-mode.png centered in the top 390x200 box
    screenshot = Image.open("assets/text-mode.png").convert("RGBA")
    screenshot.thumbnail((390, 200), Image.Resampling.LANCZOS)
    x = 20 + (390 - screenshot.width) // 2
    y = 15 + (200 - screenshot.height) // 2
    card.paste(screenshot, (x, y), screenshot)

    # 5. Footer Python badge (#3572A5)
    draw.rounded_rectangle([10, 253, 34, 277], radius=6, fill="#3572A5")

    # Load clean system font with fallback
    try:
        font_py = ImageFont.truetype("arialbd.ttf", 11)
        font_title = ImageFont.truetype("arialbd.ttf", 15)
        font_star = ImageFont.truetype("consola.ttf", 14)
    except OSError:
        font_py = font_title = font_star = ImageFont.load_default()

    draw.text((22, 265), "Py", fill="#ffffff", font=font_py, anchor="mm")
    draw.text((42, 265), "AICTCE-Batch-7-AI-Fashion-D…", fill="#ffffff", font=font_title, anchor="lm")
    draw.text((414, 265), "★ 0", fill="#8b98a8", font=font_star, anchor="rm")

    card.save(output_path, "PNG")

build_card("assets/card-0-dark.png")
build_card("assets/card-0-light.png")
print("Generated card-0-dark.png and card-0-light.png successfully!")
