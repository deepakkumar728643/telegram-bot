import re
import os
from aiogram import Bot, Dispatcher, types
from aiogram.utils import executor

API_TOKEN = os.getenv("7962332937:AAEGLeZc5-_0D1pkbgNMT2qzUCjkihKxUxU")

bot = Bot(token=API_TOKEN)
dp = Dispatcher(bot)

pattern = r"ID:\s*(\d+)\s*\|\s*User:\s*(.*?)\s*\|\s*Amount:\s*(\d+)"

@dp.message_handler()
async def handle_message(message: types.Message):
    if not message.text:
        return

    text = message.text.lower()

    if "approved" in text:
        match = re.search(pattern, message.text)
        if match:
            order_id = match.group(1)
            user = match.group(2)
            amount = match.group(3)

            await message.reply(
                f"✅ Approved\nOrder ID: {order_id}\nUser: {user}\nAmount: {amount}"
            )

if __name__ == "__main__":
    executor.start_polling(dp, skip_updates=True)
