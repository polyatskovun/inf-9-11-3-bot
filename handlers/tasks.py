from aiogram import Router, F, types

tasks_router = Router()

@tasks_router.message(F.text == "+нова задача ")
async def start_new_task(msg: types.Message):
    await msg.answer("список задач")