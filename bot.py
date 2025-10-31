import asyncio
from aiogram import Bot, Dispatcher, Router, types
from aiogram.filters import Command
from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup, WebAppInfo

# 🔹 Tokenni shu yerga yoz
bot = Bot(token="8418633696:AAE6oOrAzemZYtB1XCPeZsKk30YqR5eQCZI")
dp = Dispatcher()
router = Router()
dp.include_router(router)

# 🔹 /start komandasi uchun handler
@router.message(Command("start"))
async def start(message: types.Message):
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="MiniApp ochish",
                    web_app=WebAppInfo(url="https://profileportfoliocard.netlify.app/")
                )
            ]
        ]
    )
    await message.answer("MiniApp ochish uchun tugmani bosing 👇", reply_markup=keyboard)

# 🔹 Botni ishga tushirish
async def main():
    print("🤖 Bot ishga tushdi...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
