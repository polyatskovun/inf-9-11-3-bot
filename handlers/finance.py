from aiogram import Router, F, types

finance_router = Router()

@finance_router.message(F.text == "Статистика ")
async def ask_csv(msg: types.Message):
    await msg.answer("ТЕКСТ ВІДПОВІДІ")