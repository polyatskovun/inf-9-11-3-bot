import asyncio, os
from aiogram import Bot, Dispatcher, types
from aiogram.filters import CommandStart
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton
from dotenv import load_dotenv
from database import init_db

load_dotenv()
bot = Bot(token=os.getenv("BOT_TOKEN"))
dp = Dispatcher()
 
main_kb = ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text="Статистика"), KeyboardButton(text="заощадження")],
    [KeyboardButton(text="список справ"), KeyboardButton(text="мої плани ")]
], resize_keyboard=True)

@dp.message(CommandStart())
async def cmd_start(msg: types.Message):
    await msg.answer(f"Привіт, {msg.from_user.first_name}! Обирай дію 👇", reply_markup=main_kb)
    
async def main():
    init_db()
    await dp.start_polling(bot)
    
if __name__ == "__main__":
    asyncio.run(main()) 