"""Foundation translations. Primary language: Ukrainian; ru/en mirror the same keys.

Booking STATUS codes from the API are localized via status_label().
"""
from __future__ import annotations

DEFAULT_LANG = "uk"
LANGS = ("uk", "ru", "en")

MESSAGES: dict[str, dict[str, str]] = {
    "uk": {
        "choose_language": "Оберіть мову",
        "welcome": "Вітаємо! Це офіційний бот Hotels24 — ваш онлайн помічник для пошуку готелів та керування бронюваннями.",
        "menu_title": "Оберіть опцію:",
        "btn_booking_mgmt": "📋 Управління бронюванням",
        "btn_hotel_search": "🔎 Пошук готелю",
        "search_stub": "🚧 Пошук готелю скоро буде доступний.",
        "login_intro": "Для управління бронюванням увійдіть за номером телефону.",
        "btn_share_contact": "📱 Поділитися контактом",
        "enter_phone_manual": "Надішліть номер кнопкою нижче або введіть його вручну (напр. +380XXXXXXXXX).",
        "contact_not_yours": "Будь ласка, поділіться саме своїм контактом.",
        "phone_invalid": "Некоректний номер телефону. Спробуйте ще раз.",
        "otp_sent": "Ми надіслали код підтвердження на {phone}. Введіть його:",
        "otp_invalid": "Некоректний код. Введіть 4–8 цифр.",
        "login_success": "✅ Вхід виконано.",
        "tab_active": "Активні",
        "tab_history": "Історія",
        "bookings_empty": "Бронювань не знайдено.",
        "your_bookings": "Ваші бронювання:",
        "booking_detail": "<b>{hotel}</b>\n{address}\n\n№ броні: <b>{id}</b>\nСтатус: {status}\nЗаїзд: {frm}\nВиїзд: {to}\nНочей: {nights}\nГості: {guests}\nСума: {total} {currency}",
        "manage_title": "Оберіть дію:",
        "btn_voucher": "Отримати ваучер",
        "btn_invoice": "Отримати рахунок",
        "btn_change_dates": "Змінити дати",
        "btn_add_room": "Забронювати ще номер",
        "btn_cancel_booking": "Скасувати бронювання",
        "btn_refund": "Реквізити для повернення",
        "btn_receipt": "Надіслати квитанцію",
        "btn_back": "‹ Назад",
        "action_stub": "🚧 Ця функція в розробці.",
        "error_generic": "Сталася помилка. Спробуйте пізніше.",
        "error_auth": "Сесія завершилася. Увійдіть знову через «Управління бронюванням».",
        "btn_notifications": "🔔 Повідомлення про бронювання",
        "sub_ask_contact": "Щоб отримувати повідомлення щодо ваших бронювань тут, поділіться своїм номером телефону кнопкою нижче.",
        "sub_token_used": "Це посилання вже використане. Поділіться своїм номером телефону кнопкою нижче — і ми підключимо повідомлення.",
        "sub_token_invalid": "Посилання недійсне. Поділіться своїм номером телефону кнопкою нижче — і ми підключимо повідомлення.",
        "sub_done": "✅ Готово! Повідомлення щодо ваших бронювань ({phone}) тепер надходитимуть у цей чат.",
        "sub_resumed": "🔔 Повідомлення щодо ваших бронювань знову надходитимуть у цей чат.",
        "sub_contact_only": "Будь ласка, скористайтеся кнопкою «Поділитися контактом» — так ми переконаємося, що номер ваш.",
    },
    "ru": {
        "choose_language": "Выберите язык",
        "welcome": "Добро пожаловать! Это официальный бот Hotels24 — ваш онлайн-помощник для поиска отелей и управления бронированиями.",
        "menu_title": "Выберите опцию:",
        "btn_booking_mgmt": "📋 Управление бронированием",
        "btn_hotel_search": "🔎 Поиск отеля",
        "search_stub": "🚧 Поиск отеля скоро будет доступен.",
        "login_intro": "Для управления бронированием войдите по номеру телефона.",
        "btn_share_contact": "📱 Поделиться контактом",
        "enter_phone_manual": "Отправьте номер кнопкой ниже или введите его вручную (напр. +380XXXXXXXXX).",
        "contact_not_yours": "Пожалуйста, поделитесь именно своим контактом.",
        "phone_invalid": "Некорректный номер телефона. Попробуйте ещё раз.",
        "otp_sent": "Мы отправили код подтверждения на {phone}. Введите его:",
        "otp_invalid": "Некорректный код. Введите 4–8 цифр.",
        "login_success": "✅ Вход выполнен.",
        "tab_active": "Активные",
        "tab_history": "История",
        "bookings_empty": "Бронирования не найдены.",
        "your_bookings": "Ваши бронирования:",
        "booking_detail": "<b>{hotel}</b>\n{address}\n\n№ брони: <b>{id}</b>\nСтатус: {status}\nЗаезд: {frm}\nВыезд: {to}\nНочей: {nights}\nГости: {guests}\nСумма: {total} {currency}",
        "manage_title": "Выберите действие:",
        "btn_voucher": "Получить ваучер",
        "btn_invoice": "Получить счёт",
        "btn_change_dates": "Изменить даты",
        "btn_add_room": "Забронировать ещё номер",
        "btn_cancel_booking": "Отменить бронирование",
        "btn_refund": "Реквизиты для возврата",
        "btn_receipt": "Отправить квитанцию",
        "btn_back": "‹ Назад",
        "action_stub": "🚧 Эта функция в разработке.",
        "error_generic": "Произошла ошибка. Попробуйте позже.",
        "error_auth": "Сессия завершилась. Войдите снова через «Управление бронированием».",
        "btn_notifications": "🔔 Уведомления о бронированиях",
        "sub_ask_contact": "Чтобы получать уведомления о ваших бронированиях здесь, поделитесь своим номером телефона кнопкой ниже.",
        "sub_token_used": "Эта ссылка уже использована. Поделитесь своим номером телефона кнопкой ниже — и мы подключим уведомления.",
        "sub_token_invalid": "Ссылка недействительна. Поделитесь своим номером телефона кнопкой ниже — и мы подключим уведомления.",
        "sub_done": "✅ Готово! Уведомления о ваших бронированиях ({phone}) теперь будут приходить в этот чат.",
        "sub_resumed": "🔔 Уведомления о ваших бронированиях снова будут приходить в этот чат.",
        "sub_contact_only": "Пожалуйста, воспользуйтесь кнопкой «Поделиться контактом» — так мы убедимся, что номер ваш.",
    },
    "en": {
        "choose_language": "Choose a language",
        "welcome": "Welcome! This is the official Hotels24 bot — your online assistant for finding hotels and managing bookings.",
        "menu_title": "Choose an option:",
        "btn_booking_mgmt": "📋 Manage booking",
        "btn_hotel_search": "🔎 Hotel search",
        "search_stub": "🚧 Hotel search is coming soon.",
        "login_intro": "To manage a booking, sign in with your phone number.",
        "btn_share_contact": "📱 Share contact",
        "enter_phone_manual": "Send your number with the button below or type it (e.g. +380XXXXXXXXX).",
        "contact_not_yours": "Please share your own contact.",
        "phone_invalid": "Invalid phone number. Try again.",
        "otp_sent": "We sent a confirmation code to {phone}. Enter it:",
        "otp_invalid": "Invalid code. Enter 4–8 digits.",
        "login_success": "✅ Signed in.",
        "tab_active": "Active",
        "tab_history": "History",
        "bookings_empty": "No bookings found.",
        "your_bookings": "Your bookings:",
        "booking_detail": "<b>{hotel}</b>\n{address}\n\nBooking #: <b>{id}</b>\nStatus: {status}\nCheck-in: {frm}\nCheck-out: {to}\nNights: {nights}\nGuests: {guests}\nTotal: {total} {currency}",
        "manage_title": "Choose an action:",
        "btn_voucher": "Get voucher",
        "btn_invoice": "Get invoice",
        "btn_change_dates": "Change dates",
        "btn_add_room": "Book another room",
        "btn_cancel_booking": "Cancel booking",
        "btn_refund": "Refund details",
        "btn_receipt": "Send receipt",
        "btn_back": "‹ Back",
        "action_stub": "🚧 This feature is under development.",
        "error_generic": "Something went wrong. Try again later.",
        "error_auth": "Your session expired. Sign in again via “Manage booking”.",
        "btn_notifications": "🔔 Booking notifications",
        "sub_ask_contact": "To receive notifications about your bookings here, share your phone number using the button below.",
        "sub_token_used": "This link has already been used. Share your phone number using the button below and we'll turn on notifications.",
        "sub_token_invalid": "This link is invalid. Share your phone number using the button below and we'll turn on notifications.",
        "sub_done": "✅ Done! Notifications about your bookings ({phone}) will now arrive in this chat.",
        "sub_resumed": "🔔 Notifications about your bookings will arrive in this chat again.",
        "sub_contact_only": "Please use the “Share contact” button so we can make sure the number is yours.",
    },
}

STATUS_LABELS: dict[str, dict[str, str]] = {
    "uk": {
        "CONFIRMED": "Підтверджено", "PAID": "Оплачено", "AWAITING_PAYMENT": "Очікує оплати",
        "CANCELLATION_REQUEST": "Запит на скасування", "AWAITING_REFUND": "Очікується повернення",
        "CANCELLED": "Скасовано", "AUTO_CANCELLED": "Авто-скасовано", "REFUND": "Повернення коштів",
        "COMPLETED": "Завершено",
    },
    "ru": {
        "CONFIRMED": "Подтверждено", "PAID": "Оплачено", "AWAITING_PAYMENT": "Ожидает оплаты",
        "CANCELLATION_REQUEST": "Запрос на отмену", "AWAITING_REFUND": "Ожидается возврат",
        "CANCELLED": "Отменено", "AUTO_CANCELLED": "Авто-отменено", "REFUND": "Возврат средств",
        "COMPLETED": "Завершено",
    },
    "en": {
        "CONFIRMED": "Confirmed", "PAID": "Paid", "AWAITING_PAYMENT": "Awaiting payment",
        "CANCELLATION_REQUEST": "Cancellation request", "AWAITING_REFUND": "Refund pending",
        "CANCELLED": "Cancelled", "AUTO_CANCELLED": "Auto-cancelled", "REFUND": "Refund",
        "COMPLETED": "Completed",
    },
}


def t(lang: str | None, key: str, **params: object) -> str:
    lng = lang if lang in MESSAGES else DEFAULT_LANG
    text = MESSAGES[lng].get(key) or MESSAGES[DEFAULT_LANG].get(key, key)
    for name, value in params.items():
        text = text.replace("{" + name + "}", str(value))
    return text


def status_label(lang: str | None, code: str) -> str:
    lng = lang if lang in STATUS_LABELS else DEFAULT_LANG
    return STATUS_LABELS[lng].get(code, code)
