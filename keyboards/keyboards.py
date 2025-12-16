from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup

keyboard_info = InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text='Сопровождение сделки', callback_data='escort')],
        [InlineKeyboardButton(text='Автоэвакуатор', callback_data='tow_truck')],
        [InlineKeyboardButton(text='Выездная техническая диагностика', callback_data='diagnostics')],
        [InlineKeyboardButton(text='Автоподбор ТОП 3', callback_data='auto_top')],
        [InlineKeyboardButton(text='Подбор под ключ', callback_data='key_selection')],
        [InlineKeyboardButton(text='Автомобили с пробегом по РФ в наличии', callback_data='in_stock')],
        [InlineKeyboardButton(text='Автомобили без пробега по РФ под заказ', callback_data='for_order')],
        [
            InlineKeyboardButton(text='Корзина услуг', callback_data='basket'),
            InlineKeyboardButton(text='Очистить выбор', callback_data='clear')
        ]
    ]
)

service_markup = InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text='✅ Заказать услуги', callback_data='submit')],
        [InlineKeyboardButton(text='Вернуться в главное меню', callback_data='back')],
    ]
)

submit_markup = InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text='Вернуться в главное меню', callback_data='back')],
    ]
)

def add_to_cart_keyboard(car_id):
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text='➕ Добавить в корзину',
                    callback_data=f'add_to_cart:{car_id}'
                )
            ]
        ]
    )

def remove_from_cart_keyboard(car_id):
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text='❌ Убрать из корзины',
                    callback_data=f'remove_from_cart:{car_id}'
                )
            ]
        ]
    )