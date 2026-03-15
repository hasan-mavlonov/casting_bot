from aiogram import Router, F
from aiogram.fsm.context import FSMContext
from aiogram.types import Message, CallbackQuery

from config import Config
from database.participant_repo import create_participant, add_participant_photo
from keyboards.admin import finish_photos_keyboard
from states.admin_states import AddParticipantState


def setup_admin_handlers(config: Config) -> Router:
    router = Router()

    def is_admin(user_id: int) -> bool:
        return user_id in config.admin_ids

    @router.message(F.text == "/admin")
    async def admin_panel(message: Message) -> None:
        if not is_admin(message.from_user.id):
            await message.answer("У вас нет доступа.")
            return

        await message.answer(
            "Админ панель:\n\n"
            "/add_participant - добавить участника"
        )

    @router.message(F.text == "/add_participant")
    async def add_participant_start(message: Message, state: FSMContext) -> None:
        if not is_admin(message.from_user.id):
            await message.answer("У вас нет доступа.")
            return

        await state.set_state(AddParticipantState.waiting_for_full_name)
        await state.update_data(photo_file_ids=[])
        await message.answer("Введите полное имя участника:")

    @router.message(AddParticipantState.waiting_for_full_name)
    async def get_full_name(message: Message, state: FSMContext) -> None:
        if not is_admin(message.from_user.id):
            await message.answer("У вас нет доступа.")
            return

        full_name = message.text.strip()
        await state.update_data(full_name=full_name)
        await state.set_state(AddParticipantState.waiting_for_photos)

        await message.answer(
            "Теперь отправьте фотографии участника.\n"
            "Можно отправить несколько фото по одному.\n\n"
            "Когда закончите, нажмите кнопку ниже.",
            reply_markup=finish_photos_keyboard()
        )

    @router.message(AddParticipantState.waiting_for_photos, F.photo)
    async def collect_photos(message: Message, state: FSMContext) -> None:
        if not is_admin(message.from_user.id):
            await message.answer("У вас нет доступа.")
            return

        data = await state.get_data()
        photo_file_ids = data.get("photo_file_ids", [])

        largest_photo = message.photo[-1]
        photo_file_ids.append(largest_photo.file_id)

        await state.update_data(photo_file_ids=photo_file_ids)

        await message.answer(
            f"Фото добавлено. Всего фото: {len(photo_file_ids)}",
            reply_markup=finish_photos_keyboard()
        )

    @router.callback_query(F.data == "finish_participant_photos")
    async def finish_participant(callback: CallbackQuery, state: FSMContext) -> None:
        if not is_admin(callback.from_user.id):
            await callback.answer("Нет доступа.", show_alert=True)
            return

        data = await state.get_data()
        full_name = data.get("full_name")
        photo_file_ids = data.get("photo_file_ids", [])

        if not full_name:
            await callback.message.answer("Ошибка: имя участника не найдено.")
            await callback.answer()
            return

        if not photo_file_ids:
            await callback.message.answer("Нужно добавить хотя бы одну фотографию.")
            await callback.answer()
            return

        participant_id = await create_participant(full_name)

        for index, file_id in enumerate(photo_file_ids, start=1):
            await add_participant_photo(participant_id, file_id, index)

        await state.clear()

        await callback.message.answer(
            f"Участник сохранён.\n\n"
            f"ID: {participant_id}\n"
            f"Имя: {full_name}\n"
            f"Фото: {len(photo_file_ids)}"
        )
        await callback.answer()

    return router