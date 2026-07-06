import os
import json
import asyncio
import telegram
import google.generativeai as genai
from PIL import Image, ImageDraw, ImageFont

# সিক্রেটস থেকে ডাটা নেওয়া (নিরাপত্তার জন্য)
BOT_TOKEN = os.environ['BOT_TOKEN']
GEMINI_API_KEY = os.environ['GEMINI_API_KEY']
CHANNEL_ID = "@EnglishGrammarEX"
DIRECT_LINK = "https://www.effectivecpmnetwork.com/d3zp257u?key=17a91a0db9aa186628c02308b1b20e9a"

def create_notebook_image(text_content):
    # খাতার পাতার মতো ছবি তৈরি (সাদা ব্যাকগ্রাউন্ড, নীল লাইন, লাল মার্জিন)
    width, height = 800, 800
    img = Image.new('RGB', (width, height), color=(255, 255, 255))
    draw = ImageDraw.Draw(img)
    
    # রুল টানা
    for y in range(100, height, 40):
        draw.line([(0, y), (width, y)], fill=(173, 216, 230), width=2)
    # মার্জিন টানা
    draw.line([(100, 0), (100, height)], fill=(255, 100, 100), width=3)
    
    try:
        font = ImageFont.truetype("arial.ttf", 24)
    except:
        font = ImageFont.load_default()
    
    lines = text_content.split('\n')
    y_text = 105
    for line in lines:
        draw.text((120, y_text), line, font=font, fill=(0, 0, 139))
        y_text += 40
        if y_text > height - 50:
            break
            
    img_path = "notebook_note.png"
    img.save(img_path)
    return img_path

async def main():
    genai.configure(api_key=GEMINI_API_KEY)
    model = genai.GenerativeModel('gemini-pro')
    
    # এআই-কে JSON ফরম্যাটে ডাটা দেওয়ার নির্দেশ
    prompt = """
    Act as an expert English Grammar teacher. Choose a random advanced English grammar topic.
    Return ONLY a valid JSON object with the following keys:
    "seo_caption": "A highly SEO optimized Telegram post caption with trending hashtags explaining the topic.",
    "notebook_text": "5-6 short, highly important bullet points about the topic to write on a notebook image.",
    "questions": A list of exactly 5 dictionary objects. Each object must have:
      "q": "The extremely tough grammar question",
      "options": ["Option A", "Option B", "Option C", "Option D"],
      "correct_index": Integer from 0 to 3 representing the correct option.
    Do not use markdown blocks (```json), just return raw JSON text.
    """
    
    response = model.generate_content(prompt)
    try:
        raw_text = response.text.strip().removeprefix('```json').removesuffix('```').strip()
        data = json.loads(raw_text)
    except Exception as e:
        print("JSON Parsing Error:", e)
        return

    bot = telegram.Bot(token=BOT_TOKEN)
    
    # ১. খাতার ছবি ও এসইও ক্যাপশন পোস্ট করা
    img_path = create_notebook_image(data["notebook_text"])
    caption_text = (
        f"📚 <b>ADVANCED GRAMMAR MASTERY</b>\n\n"
        f"{data['seo_caption']}\n\n"
        f"🔗 <a href='{DIRECT_LINK}'>Read the Full Advanced Guide Here</a>"
    )
    
    with open(img_path, 'rb') as photo:
        await bot.send_photo(
            chat_id=CHANNEL_ID,
            photo=photo,
            caption=caption_text,
            parse_mode='HTML'
        )
    
    # ২. ৫টি কঠিন এমসিকিউ কুইজ পোস্ট করা
    explanation_text = (
        "🎯 <b>STILL CONFUSED?</b>\n\n"
        "<i>Master this advanced rule and make your English grammar 10x stronger!</i>\n\n"
        f"👉 <a href='{DIRECT_LINK}'>CLICK HERE FOR THE FULL EXPLANATION</a>"
    )
    
    for idx, item in enumerate(data["questions"]):
        await asyncio.sleep(3) # পোস্টগুলোর মাঝে ৩ সেকেন্ড গ্যাপ
        await bot.send_poll(
            chat_id=CHANNEL_ID,
            question=f"💡 Q{idx+1}: {item['q']}",
            options=item['options'],
            type='quiz',
            correct_option_id=item['correct_index'],
            is_anonymous=True, # চ্যানেলে পোল বেনামি হতে বাধ্য
            explanation=explanation_text,
            explanation_parse_mode='HTML'
        )

if __name__ == "__main__":
    asyncio.run(main())
        
