from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import StatesGroup, State
from aiogram import Router
from aiogram.types import Message
from api.api import add_anime

router = Router()

class Anime(StatesGroup):
    name = State()
    dis = State()
    img_url = State()

@router.message(Command("add_anime"))
async def add_anime_cmd(message: Message, state: FSMContext):
    await message.answer("Lets you add a new anime")
    await message.answer("Write the name of the anime")
    await state.set_state(Anime.name)

@router.message(Anime.name)
async def set_anime_name(message: Message, state: FSMContext):
    await state.update_data(name=message.text)
    await message.answer("Write the description of the anime")
    await state.set_state(Anime.dis)

@router.message(Anime.dis)
async def set_anime_dis(message: Message, state: FSMContext):
    await state.update_data(dis=message.text)
    await message.answer("Add a img url")
    await state.set_state(Anime.img_url)

@router.message(Anime.img_url)
async def set_anime_img_url(message: Message, state: FSMContext):
    await state.update_data(img_url=message.text)
    data = await state.get_data()
    await add_anime(data)
    await message.answer("The new anime has been added")
    await state.clear()