import os
import telegram
import asyncio
import google.generativeai as genai

BOT_TOKEN = os.environ['BOT_TOKEN']
GEMINI_API_KEY = os.environ['GEMINI_API_KEY']
CHANNEL_ID = "@EnglishGrammarEX"
DIRECT_LINK = "https://www.effectivecpmnetwork.com/d3zp257u?key=17a91a0db9aa186628c02308b1b20e9a"

async def main():
    genai.configure(api_key=GEMINI_API_KEY)
    model = genai.GenerativeModel('gemini-pro')
    
    # এআই-কে আরও প্রফেশনাল প্রশ্ন করতে বলছি
    prompt = "Give a very short, tricky English grammar question for students. Return format: Question|OptionA|OptionB|OptionC|OptionD|CorrectIndex(0-3)"
    response = model.generate_content(prompt)
    q_data = response.text.strip().split('|')
    
    bot = telegram.Bot(token=BOT_TOKEN)
    
    # হাই-ভিউ ডিজাইন (HTML Mode)
    # এখানে আমরা 'প্রো-টিপ' এবং 'চ্যালেঞ্জ' ব্যবহার করছি যা এনগেজমেন্ট বাড়ায়
    question_text = (
        f"🏆 <b>DAILY GRAMMAR MASTERY</b>\n\n"
        f"<i>Can you pass the test that 90% of students fail?</i>\n\n"
        f"━━━━━━━━━━━━━━━\n"
        f"<b>Q: {q_data[0]}</b>\n"
        f"━━━━━━━━━━━━━━━\n"
        f"<i>👇 Choose your answer below:</i>"
    )
    
    explanation_text = (
        f"🎯 <b>STILL CONFUSED?</b>\n\n"
        f"<i>Don't worry! Mastering this rule will make your English grammar 10x stronger.</i>\n\n"
        f"✨ <b>Get the full step-by-step logic here:</b>\n"
        f"👉 <a href='{DIRECT_LINK}'>CLICK TO UNLOCK THE TRICK</a>"
    )
    
    await bot.send_poll(
        chat_id=CHANNEL_ID,
        question=question_text,
        options=[q_data[1], q_data[2], q_data[3], q_data[4]],
        type='quiz',
        correct_option_id=int(q_data[5]),
        is_anonymous=False,
        explanation=explanation_text,
        explanation_parse_mode='HTML'
    )

if __name__ == "__main__":
    asyncio.run(main())
    
