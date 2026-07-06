import os
import telegram
import asyncio
import google.generativeai as genai

BOT_TOKEN = os.environ['BOT_TOKEN']
GEMINI_API_KEY = os.environ['GEMINI_API_KEY']
CHANNEL_ID = "@EnglishGrammarEX"
DIRECT_LINK = "https://www.effectivecpmnetwork.com/d3zp257u?key=17a91a0db9aa186628c02308b1b20e9a"

def clean_data(text):
    return text.replace("**", "").replace("*", "").strip()

async def main():
    genai.configure(api_key=GEMINI_API_KEY)
    model = genai.GenerativeModel('gemini-pro')
    
    # এআই প্রম্পট আপডেট: এখানে অত্যন্ত কঠিন এবং ভিন্ন ভিন্ন প্রশ্ন তৈরির নির্দেশ দেওয়া হয়েছে
    prompt = (
        "Generate one extremely advanced, confusing, and tricky English grammar question "
        "(advanced level like GMAT, SAT, or TOEFL) that most fluent speakers get wrong. "
        "Ensure the question is entirely unique and different from previous ones. "
        "Return exactly in this format without any extra text or spaces: "
        "Question|OptionA|OptionB|OptionC|OptionD|CorrectIndex(0-3)"
    )
    
    response = model.generate_content(prompt)
    q_data = response.text.split('|')
    
    question = clean_data(q_data[0])
    options = [clean_data(q_data[1]), clean_data[2].strip(), clean_data[3].strip(), clean_data[4].strip()]
    correct_idx = int(clean_data(q_data[5]))
    
    bot = telegram.Bot(token=BOT_TOKEN)
    
    # ক্লিক বাড়ানোর জন্য হাই-কনভার্টিং ডিজাইন
    explanation_text = (
        "🎯 <b>STILL CONFUSED?</b>\n\n"
        "<i>Don't worry! Master this advanced rule and make your English grammar 10x stronger.</i>\n\n"
        f"👉 <a href='{DIRECT_LINK}'>CLICK TO UNLOCK THE TRICK</a>"
    )
    
    await bot.send_poll(
        chat_id=CHANNEL_ID,
        question=f"🧠 HARD CHALLENGE: {question}",
        options=options,
        type='quiz',
        correct_option_id=correct_idx,
        is_anonymous=False,
        explanation=explanation_text,
        explanation_parse_mode='HTML'
    )

if __name__ == "__main__":
    asyncio.run(main())
    
