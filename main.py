import telebot
from config import TOKEN
import requests
import json
bot = telebot.TeleBot(TOKEN)
@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "Привет! Я экологический бот если нужна помощь пиши /help")
@bot.message_handler(content_types=["text"])
def II (message):
    response = requests.post(
  url="https://openrouter.ai/api/v1/chat/completions",
  headers={
    "Authorization": "Bearer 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",
    "Content-Type": "application/json",
    "HTTP-Referer": "<YOUR_SITE_URL>", # Optional. Site URL for rankings on openrouter.ai.
    "X-Title": "<YOUR_SITE_NAME>", # Optional. Site title for rankings on openrouter.ai.
  },
  data=json.dumps({
    "model": "tngtech/deepseek-r1t2-chimera:free",
    "messages": [
      {
        "role": "user",
        "content": message.text
      }
    ]
  })
)
    bot.send_message(message.chat.id, response.json()['choices'][0]['message']['content'])
bot.infinity_polling() 
