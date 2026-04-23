import asyncio
from aiogram import Bot, Dispatcher
from comands.comands import router as comands_router
from state.state import router as state_router
TOKEN = '8529864324:AAGMjO2GRkvGncBq-E3TpHrFDVWyVcOxiGM'

bot = Bot(token=TOKEN)
dp = Dispatcher()
dp.include_router(comands_router)
dp.include_router(state_router)

async def main():
    await dp.start_polling(bot)

if __name__ == '__main__':
    print("Starting bot...")
    asyncio.run(main())