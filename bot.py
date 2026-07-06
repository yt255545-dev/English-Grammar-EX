import os
import telegram
import google.generativeai as genai

BOT_TOKEN = os.environ['BOT_TOKEN']
GEMINI_API_KEY = os.environ['GEMINI_API_KEY']
CHANNEL_ID = "@EnglishGrammarEX" 
DIRECT_LINK = "https://www.effectivecpmnetwork.com/d3zp257u?key=17a91a0db9aa186628c02308b1b20e9a"

def generate_quiz():
    genai.configure(api_key=GEMINI_API_KEY)
    model = genai.GenerativeModel('gemini-pro')
    prompt = "Create a tricky English grammar question. Return exactly: Question|OptionA|OptionB|OptionC|OptionD|CorrectIndex(0-3)"
    response = model.generate_content(prompt)
    return response.text.strip().split('|')

def main():
    bot = telegram.Bot(token=BOT_TOKEN)
    try:
        q_data = generate_quiz()
        # ডিজাইনসহ প্রশ্ন
        question_text = f"🚨 **GRAMMAR CHALLENGE** 🚨\n\n💡 *Can you solve this tricky one?*\n\n{q_data[0]}"
        
        bot.send_poll(
            chat_id=CHANNEL_ID,
            question=question_text,
            options=[q_data[1], q_data[2], q_data[3], q_data[4]],
            type='quiz',
            correct_option_id=int(q_data[5]),
            is_anonymous=False,
            explanation=f"🔥 *WANT THE FULL EXPLANATION?*\n\n👉 [CLICK HERE TO SEE THE RULE & SOLUTION]({DIRECT_LINK})",
            explanation_parse_mode='Markdown'
        )
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    main()
  
