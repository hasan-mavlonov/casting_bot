from aiogram.fsm.state import State, StatesGroup


class AddParticipantState(StatesGroup):
    waiting_for_full_name = State()
    waiting_for_photos = State()