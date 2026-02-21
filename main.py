from aiogram import F, Router, types, Bot, Dispatcher
from aiogram.filters.command import Command
from dotenv import load_dotenv

import asyncio
import logging
import os

logging.basicConfig(level=logging.INFO)

load_dotenv()

BOT_TOKEN = os.getenv("TG_BOT_TOKEN")
bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()



@dp.message(Command("start"))
async def start(message: types.Message):
    await message.answer('Привет! Я скину тебе айди файла, который ты мне отправишь или перешлёшь)')

@dp.message(F.photo)
async def get_photo_id(message: types.Message):
    photo = message.photo[-1]
    await message.answer(f'🖼 ID фото: <code>{photo.file_id}</code>", parse_mode="HTML')

@dp.message(F.document)
async def get_doc_id(message: types.Message):
    document = message.document
    await message.answer(f"📄 ID документа: <code>{document.file_id}</code>\n"
                        f"Название: {document.file_name}", parse_mode="HTML")

@dp.message(F.audio)
async def get_audio_id(message: types.Message):
    audio = message.audio
    await message.answer(f"🎵 ID аудио: <code>{audio.file_id}</code>\n"
                        f"Исполнитель: {audio.performer} - {audio.title}", parse_mode="HTML")

@dp.message(F.voice)
async def get_voice_id(message: types.Message):
    voice = message.voice
    await message.answer(f"🎤 ID голосового: <code>{voice.file_id}</code>", parse_mode="HTML")

@dp.message(F.sticker)
async def get_sticker_id(message: types.Message):
    sticker = message.sticker
    await message.answer(f"😎 ID стикера: <code>{sticker.file_id}</code>", parse_mode="HTML")

@dp.message(F.animation)  # Для GIF
async def get_animation_id(message: types.Message):
    animation = message.animation
    await message.answer(f"🎞 ID GIF: <code>{animation.file_id}</code>", parse_mode="HTML")

# Универсальный обработчик для любых медиафайлов
@dp.message(F.media_group_id)  # Для групп медиафайлов
async def get_media_group_id(message: types.Message):
    await message.answer(f"📦 ID группы медиафайлов: <code>{message.media_group_id}</code>", parse_mode="HTML")

#=========================================
# Более компактный вариант

# @dp.message(F.photo | F.document | F.video | F.audio | F.voice | F.sticker | F.animation)
# async def get_any_file_id(message: types.Message):
#     file_types = {
#         'photo': message.photo[-1] if message.photo else None,
#         'document': message.document,
#         'video': message.video,
#         'audio': message.audio,
#         'voice': message.voice,
#         'sticker': message.sticker,
#         'animation': message.animation
#     }
    
#     for file_type, file_obj in file_types.items():
#         if file_obj:
#             await message.answer(
#                 f"📁 Тип: {file_type}\n"
#                 f"🆔 ID: <code>{file_obj.file_id}</code>", 
#                 parse_mode="HTML"
#             )
#             break
#=========================================


async def main():

    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())