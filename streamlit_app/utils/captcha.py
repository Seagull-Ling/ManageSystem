'''
@coding=UTF-8
@auther:Student Management System
@time:2026-04
@ui:Captcha Generator (大小写不敏感)
'''

import random
import string
import io
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import streamlit as st

GENE_NUMBER = 4

def generate_captcha_text():
    source = list(string.ascii_letters)
    for index in range(0, 10):
        source.append(str(index))
    return ''.join(random.sample(source, GENE_NUMBER))

def generate_captcha_image(text, width=120, height=40):
    bgcolor = 'lightblue'
    fontcolor = (0, 0, 255)
    linecolor = (255, 0, 0)
    
    image = Image.new('RGB', (width, height), bgcolor)
    font = ImageFont.load_default()
    
    try:
        import os
        font_paths = [
            'C:\\Windows\\Fonts\\TIMESBD.TTF',
            'C:\\Windows\\Fonts\\arial.ttf',
            '/System/Library/Fonts/NewYork.ttf',
            '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
        ]
        for fp in font_paths:
            if os.path.exists(fp):
                font = ImageFont.truetype(fp, 28)
                break
    except:
        font = ImageFont.load_default()
    
    draw = ImageDraw.Draw(image)
    
    try:
        bbox = font.getbbox(text)
        font_width = bbox[2] - bbox[0]
        font_height = bbox[3] - bbox[1]
    except:
        font_width, font_height = 80, 30
    
    x = (width - font_width) / 2
    y = (height - font_height) / 2
    
    draw.text((x, y), text, font=font, fill=fontcolor)
    
    for _ in range(random.randint(1, 3)):
        begin = (random.randint(0, width), random.randint(0, height))
        end = (random.randint(0, width), random.randint(0, height))
        draw.line([begin, end], fill=linecolor)
    
    image = image.filter(ImageFilter.EDGE_ENHANCE_MORE)
    
    buf = io.BytesIO()
    image.save(buf, format='PNG')
    buf.seek(0)
    
    return buf

def verify_captcha(user_input, correct_code):
    return user_input.upper() == correct_code.upper()

def init_captcha():
    if 'captcha_code' not in st.session_state:
        st.session_state.captcha_code = generate_captcha_text()
    if 'captcha_image' not in st.session_state:
        st.session_state.captcha_image = generate_captcha_image(st.session_state.captcha_code)

def refresh_captcha():
    st.session_state.captcha_code = generate_captcha_text()
    st.session_state.captcha_image = generate_captcha_image(st.session_state.captcha_code)
