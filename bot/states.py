"""FSM states for the multi-step flows."""
from aiogram.fsm.state import State, StatesGroup


class Login(StatesGroup):
    awaiting_phone = State()
    awaiting_otp = State()


class Subscribe(StatesGroup):
    # Waiting for the user's own contact to subscribe to booking notifications.
    awaiting_contact = State()
