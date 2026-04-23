from aiogram import Router, F
from aiogram.filters import Command
from aiogram.types import Message, InlineKeyboardMarkup, InlineKeyboardButton, CallbackQuery
from api.api import get_all_anime, add_anime_fav

router = Router()

@router.message(Command("start"))
async def start_cmd(message: Message):
    await message.answer("The tg-bot about anime")

@router.message(Command("all_anime"))
async def all_anime_cmd(message: Message):
    data = await get_all_anime()
    for anime in data:
        keboard = InlineKeyboardMarkup(
            inline_keyboard=[
                [InlineKeyboardButton(text="Add to fav", callback_data=f"{anime['id']}")],
            ]
        )
        await message.answer(f"Name: {anime['name']}, \nDiscription: {anime['dis']} \n\n{anime['img_url']}", reply_markup=keboard)
@router.callback_query(F.data)
async def add_anime_fav_cmd(callback: CallbackQuery):
    data = await get_all_anime()
    await callback.message.answer(callback.data)
    for anime in data:
        if anime['id'] == callback.data:
            await add_anime_fav(anime)
    await callback.message.answer("Anime added to fav")
