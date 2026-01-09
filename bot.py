from aiogram import Bot, Dispatcher, types, F
import asyncio
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardMarkup, InlineKeyboardButton

TOKEN="8496211071:AAG4UHmnWf0olJGlxMHTRAC2ral7CUc3SzA"
bot=Bot(token=TOKEN)
dp=Dispatcher()

inline_menyu = InlineKeyboardMarkup(
    inline_keyboard=[
        [
             InlineKeyboardButton(text="Media haqida malumot", callback_data="Media haqida malumot"),
             InlineKeyboardButton(text="bekor qilish", callback_data='bekor qilish')
        ]
    ]
)

menyu=ReplyKeyboardMarkup(
    keyboard=[
        [ KeyboardButton(text="rasm yuborish")
        ],
        [
            KeyboardButton(text="audio yuborish"),
            KeyboardButton(text="voice yuborish")
        ]
    ], resize_keyboard=True
    
)

@dp.message(F.text == "/start")
async def start_command(message: types.Message):
    await message.answer("Assalomu alaykum! Media botga xush kelibsiz", reply_markup=menyu )

@dp.message(F.text == "/malumot")
async def start_command(message: types.Message):
    await message.answer("Assalomu alaykum! nma yordam kk", reply_markup=inline_menyu )


@dp.message(F.text)
async def text_check(message: types.Message):
    if F.text==F.text:
        await message.answer("Siz text yubordingiz")
    else:
        await message.answer("siz boshqa narsa junatdingiz")


@dp.message(F.video)
async def return_text(message: types.Message):
    await message.answer("Siz video yubordingiz")
    video_id = message.video.file_id
    await message.answer_video(video=video_id, caption="video qaytarildi")

@dp.message(F.photo)
async def return_text(message: types.Message):
    await message.answer("Siz photo yubordingiz")
    photo_id = message.photo[-1].file_id
    await message.answer_photo(photo=photo_id, caption="photo qaytarildi")

@dp.message(F.animation)
async def return_text(message: types.Message):
    await message.answer("Siz animation yubordingiz")
    animation_id = message.animation.file_id
    await message.answer_animation(animation=animation_id, caption="animation qaytarildi")

@dp.message(F.audio)
async def return_text(message: types.Message):
    await message.answer("Siz audio yubordingiz")
    audio_id = message.audio.file_id
    await message.answer_audio(audio=audio_id, caption="audio qaytarildi")

@dp.message(F.document)
async def return_text(message: types.Message):
    await message.answer("Siz document yubordingiz")
    document_id = message.document.file_id
    await message.answer_document(document=document_id, caption="document qaytarildi")

@dp.message(F.sticker)
async def return_text(message: types.Message):
    await message.answer("Siz sticker yubordingiz")
    sticker_id = message.sticker.file_id
    await message.answer_sticker(sticker=sticker_id, caption="sticker qaytarildi")

@dp.message(F.story)
async def return_text(message: types.Message):
    await message.answer("Siz story yubordingiz")
    story_id = message.story.file_id
    await message.answer_video(video=story_id, caption="story qaytarildi")

@dp.message(F.video_note)
async def return_text(message: types.Message):
    await message.answer("Siz video_note yubordingiz")
    video_note_id = message.video_note.file_id
    await message.answer_video(video=video_note_id, caption="video_note qaytarildi")

@dp.message(F.voice)
async def return_text(message: types.Message):
    await message.answer("Siz voice yubordingiz")
    voice_id = message.voice.file_id
    await message.answer_voice(voice=voice_id, caption="voice qaytarildi")

@dp.message(F.checlist)
async def return_text(message: types.Message):
    await message.answer("Siz checklist yubordingiz")
    checklist_id = message.checklist.file_id
    await message.answer_video(video=checklist_id, caption="checklist qaytarildi")

@dp.message(F.contact)
async def return_text(message: types.Message):
    await message.answer("Siz contact yubordingiz")
    contact_id = message.contact.file_id
    await message.answer_video(video=contact_id, caption="contact qaytarildi")



async def main():
    print("Bot is start...")
    await dp.start_polling(bot)

if __name__=='__main__':
    asyncio.run(main())