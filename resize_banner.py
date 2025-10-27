#!/usr/bin/env python3
"""
Script để sửa ảnh banner SUVIP từ dọc sang ngang 1920x1080
"""

import os
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

def create_horizontal_banner(input_path, output_path="suvip-banner-1920x1080.png"):
    """
    Tạo banner ngang 1920x1080 từ ảnh gốc
    """
    try:
        # Mở ảnh gốc
        if os.path.exists(input_path):
            original = Image.open(input_path)
            print(f"✅ Đã mở ảnh gốc: {input_path}")
            print(f"📏 Kích thước gốc: {original.size}")
        else:
            print(f"❌ Không tìm thấy file: {input_path}")
            return False
        
        # Tạo canvas mới 1920x1080
        canvas = Image.new('RGB', (1920, 1080), (0, 0, 0))
        
        # Tạo gradient background
        gradient = create_gradient_background(1920, 1080)
        canvas.paste(gradient, (0, 0))
        
        # Xử lý ảnh gốc
        processed_image = process_original_image(original)
        
        # Tạo layout ngang
        create_horizontal_layout(canvas, processed_image)
        
        # Lưu ảnh
        canvas.save(output_path, 'PNG', quality=95)
        print(f"✅ Đã lưu banner ngang: {output_path}")
        print(f"📏 Kích thước mới: 1920x1080")
        
        return True
        
    except Exception as e:
        print(f"❌ Lỗi: {str(e)}")
        return False

def create_gradient_background(width, height):
    """
    Tạo background gradient tối với hiệu ứng ánh sáng vàng
    """
    # Tạo gradient từ đen sang đỏ sẫm
    gradient = Image.new('RGB', (width, height))
    draw = ImageDraw.Draw(gradient)
    
    for y in range(height):
        # Gradient từ đen sang đỏ sẫm
        r = int(20 + (y / height) * 30)
        g = int(10 + (y / height) * 15)
        b = int(10 + (y / height) * 15)
        color = (r, g, b)
        
        draw.line([(0, y), (width, y)], fill=color)
    
    # Thêm hiệu ứng ánh sáng vàng ở giữa
    light_effect = Image.new('RGBA', (width, height), (0, 0, 0, 0))
    light_draw = ImageDraw.Draw(light_effect)
    
    # Vẽ ánh sáng vàng ở giữa
    center_x, center_y = width // 2, height // 2
    for i in range(200, 0, -5):
        alpha = int(50 * (i / 200))
        color = (255, 215, 0, alpha)
        light_draw.ellipse([center_x-i, center_y-i, center_x+i, center_y+i], fill=color)
    
    # Kết hợp gradient và hiệu ứng ánh sáng
    result = Image.alpha_composite(gradient.convert('RGBA'), light_effect)
    return result.convert('RGB')

def process_original_image(original):
    """
    Xử lý ảnh gốc để phù hợp với layout mới
    """
    # Resize ảnh gốc để phù hợp
    max_height = 800
    ratio = max_height / original.height
    new_width = int(original.width * ratio)
    
    resized = original.resize((new_width, max_height), Image.Resampling.LANCZOS)
    
    # Thêm hiệu ứng glow
    glow = resized.copy()
    glow = glow.filter(ImageFilter.GaussianBlur(radius=10))
    
    # Tăng độ sáng cho hiệu ứng glow
    enhancer = ImageEnhance.Brightness(glow)
    glow = enhancer.enhance(1.5)
    
    return resized, glow

def create_horizontal_layout(canvas, processed_image):
    """
    Tạo layout ngang với các phần tử
    """
    original, glow = processed_image
    draw = ImageDraw.Draw(canvas)
    
    # Tính toán vị trí các phần tử
    canvas_width, canvas_height = canvas.size
    original_width, original_height = original.size
    
    # Phần 1: Ảnh gốc (bên trái)
    left_x = 50
    left_y = (canvas_height - original_height) // 2
    
    # Paste glow effect trước
    glow_x = left_x - 20
    glow_y = left_y - 20
    canvas.paste(glow, (glow_x, glow_y), glow)
    
    # Paste ảnh gốc
    canvas.paste(original, (left_x, left_y))
    
    # Phần 2: Text ở giữa
    center_x = canvas_width // 2
    center_y = canvas_height // 2
    
    # Tạo text "SUVIP"
    try:
        # Sử dụng font mặc định nếu không có font tùy chỉnh
        font_large = ImageFont.load_default()
        font_medium = ImageFont.load_default()
    except:
        font_large = ImageFont.load_default()
        font_medium = ImageFont.load_default()
    
    # Vẽ text SUVIP
    suvip_text = "SUVIP"
    suvip_bbox = draw.textbbox((0, 0), suvip_text, font=font_large)
    suvip_width = suvip_bbox[2] - suvip_bbox[0]
    suvip_x = center_x - suvip_width // 2
    suvip_y = center_y - 100
    
    # Vẽ outline cho text
    outline_color = (255, 215, 0)  # Vàng
    for dx in [-2, -1, 0, 1, 2]:
        for dy in [-2, -1, 0, 1, 2]:
            if dx != 0 or dy != 0:
                draw.text((suvip_x + dx, suvip_y + dy), suvip_text, fill=(0, 0, 0), font=font_large)
    
    # Vẽ text chính
    draw.text((suvip_x, suvip_y), suvip_text, fill=outline_color, font=font_large)
    
    # Vẽ text "GAME BÀI"
    game_text = "GAME BÀI"
    game_bbox = draw.textbbox((0, 0), game_text, font=font_medium)
    game_width = game_bbox[2] - game_bbox[0]
    game_x = center_x - game_width // 2
    game_y = center_y - 50
    
    # Vẽ outline cho text
    for dx in [-1, 0, 1]:
        for dy in [-1, 0, 1]:
            if dx != 0 or dy != 0:
                draw.text((game_x + dx, game_y + dy), game_text, fill=(0, 0, 0), font=font_medium)
    
    draw.text((game_x, game_y), game_text, fill=outline_color, font=font_medium)
    
    # Vẽ text "ĐỔI THƯỞNG"
    reward_text = "ĐỔI THƯỞNG"
    reward_bbox = draw.textbbox((0, 0), reward_text, font=font_medium)
    reward_width = reward_bbox[2] - reward_bbox[0]
    reward_x = center_x - reward_width // 2
    reward_y = center_y
    
    # Vẽ outline cho text
    for dx in [-1, 0, 1]:
        for dy in [-1, 0, 1]:
            if dx != 0 or dy != 0:
                draw.text((reward_x + dx, reward_y + dy), reward_text, fill=(0, 0, 0), font=font_medium)
    
    draw.text((reward_x, reward_y), reward_text, fill=outline_color, font=font_medium)
    
    # Phần 3: Website info (bên phải)
    right_x = canvas_width - 300
    right_y = center_y - 50
    
    # Vẽ text "SU11.VIP"
    website_text = "SU11.VIP"
    website_bbox = draw.textbbox((0, 0), website_text, font=font_medium)
    website_width = website_bbox[2] - website_bbox[0]
    website_x = right_x + (300 - website_width) // 2
    website_y = right_y
    
    draw.text((website_x, website_y), website_text, fill=(255, 255, 255), font=font_medium)
    
    # Vẽ slogan
    slogan_text = "Cổng game giải trí số 1 Việt Nam"
    slogan_bbox = draw.textbbox((0, 0), slogan_text, font=font_medium)
    slogan_width = slogan_bbox[2] - slogan_bbox[0]
    slogan_x = right_x + (300 - slogan_width) // 2
    slogan_y = right_y + 50
    
    draw.text((slogan_x, slogan_y), slogan_text, fill=(255, 255, 255), font=font_medium)

def main():
    """
    Hàm chính
    """
    print("🎨 SUVIP Banner Converter - Dọc sang Ngang 1920x1080")
    print("=" * 50)
    
    # Tìm file banner gốc
    possible_paths = [
        "public/src/vtd/img/banner.png",
        "public/src/vtd/img/banner-auth.webp",
        "public/src/vtd/img/banner_bill.jpg"
    ]
    
    input_path = None
    for path in possible_paths:
        if os.path.exists(path):
            input_path = path
            break
    
    if not input_path:
        print("❌ Không tìm thấy file banner gốc!")
        print("💡 Hãy đặt file ảnh banner vào thư mục hiện tại và chạy lại script")
        return
    
    print(f"📁 File gốc: {input_path}")
    
    # Tạo banner ngang
    success = create_horizontal_banner(input_path)
    
    if success:
        print("\n🎉 Hoàn thành! Banner đã được chuyển đổi thành công!")
        print("📁 File kết quả: suvip-banner-1920x1080.png")
        print("📏 Kích thước: 1920x1080 (ngang)")
    else:
        print("\n❌ Có lỗi xảy ra trong quá trình chuyển đổi!")

if __name__ == "__main__":
    main()