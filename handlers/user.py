from aiogram import F, Router
from aiogram.filters import CommandStart, Command
from aiogram.types import CallbackQuery
from lexicon.lexicon import LEXICON_RU
from keyboards.keyboards import (keyboard_info,
                                 add_to_cart_keyboard,
                                 remove_from_cart_keyboard,
                                 service_markup,
                                 submit_markup)
from services.services import parser
from database.db import (add_to_basket,
                         add_user,
                         get_user_basket,
                         remove_from_basket)

user_router = Router()

basket = {}

@user_router.message(CommandStart())
async def process_start_command(message):
    add_user(int(message.from_user.id))
    await message.answer(
        text=LEXICON_RU['/start'],
        reply_markup=keyboard_info
    )


@user_router.message(Command(commands=['services']))
async def process_services_command(message):
    await message.answer(
        text=LEXICON_RU['/services'],
        reply_markup=keyboard_info
    )


@user_router.message(Command(commands=['help']))
async def process_help_command(message):
    await message.answer(
        text=LEXICON_RU['/help']
    )


@user_router.callback_query(F.data == 'auto_top')
async def process_auto_top(callback: CallbackQuery):
    auto_top = parser.get_top_cars()
    for title, data in auto_top.items():
        text = parser.format_one_car(title, data)
        await callback.message.answer(text,
                                      reply_markup=add_to_cart_keyboard(data['id']))


@user_router.callback_query(F.data == 'in_stock')
async def process_in_stock(callback: CallbackQuery):
    auto_top = parser.get_cars_with_mileage()
    for title, data in auto_top.items():
        text = parser.format_one_car(title, data)
        await callback.message.answer(text,
                                      reply_markup=add_to_cart_keyboard(data['id']))


@user_router.callback_query(F.data == 'for_order')
async def process_for_order(callback: CallbackQuery):
    auto_top = parser.get_cars_without_mileage()
    for title, data in auto_top.items():
        text = parser.format_one_car(title, data)
        await callback.message.answer(text,
                                      reply_markup=add_to_cart_keyboard(data['id']))


@user_router.callback_query(F.data.startswith('add_to_cart'))
async def process_add_basket(callback):
    await callback.answer()

    car_id = callback.data.split(':')[1]
    user_id = callback.from_user.id

    add_to_basket(user_id, car_id)


@user_router.message(Command(commands=['basket']))
async def process_basket_command(message):
    user_id = message.from_user.id
    cars = get_user_basket(user_id)
    for id, title, *data in cars:
        await message.answer(text=(
            f"🚗 <b>{title}</b>\n"
            f"💰 <i>{data[0]} ₽</i>\n"
            f"⚙️ {data[1]}\n"
            f"📏 Пробег: {data[2] if len(data) == 4 else '0 км'}\n"
            f"🔗 {data[-1]}"
        ),
        reply_markup=remove_from_cart_keyboard(id))


@user_router.callback_query(F.data.startswith('remove_from_cart'))
async def process_add_basket(callback):
    await callback.message.delete()
    await callback.answer()

    car_id = callback.data.split(':')[1]
    user_id = callback.from_user.id

    remove_from_basket(user_id, car_id)

@user_router.callback_query(F.data == 'basket')
async def process_basket_command_2(callback):
    user_id = callback.from_user.id
    cars = get_user_basket(user_id)
    for id, title, *data in cars:
        await callback.message.answer(text=(
            f"🚗 <b>{title}</b>\n"
            f"💰 <i>{data[0]} ₽</i>\n"
            f"⚙️ {data[1]}\n"
            f"📏 Пробег: {data[2] if len(data) == 4 else '0 км'}\n"
            f"🔗 {data[-1]}"
        ),
        reply_markup=remove_from_cart_keyboard(id))


@user_router.callback_query(F.data == 'escort')
async def process_escort_command(callback):
    await callback.message.edit_text(text=(
        'Ваши выбранные услуги:\n'
        'Сопровождение сделки (стоимость 3000р)\n\n'
        'Общая сумма услуг 3000р'
    ),
    reply_markup=service_markup)

    await callback.answer()


@user_router.callback_query(F.data == 'tow_truck')
async def process_tow_truck_command(callback):
    await callback.message.edit_text(text=(
        'Ваши выбранные услуги:\n'
        'Авто-эвакуатор (стоимость 2500р)\n\n'
        'Общая сумма услуг 2500р'
    ),
    reply_markup=service_markup)

    await callback.answer()


@user_router.callback_query(F.data == 'diagnostics')
async def process_diagnostics_command(callback):
    await callback.message.edit_text(text=(
        'Ваши выбранные услуги:\n'
        'Выездная техническая диагностика (стоимость 1500р)\n\n'
        'Общая сумма услуг 2500р'
    ),
    reply_markup=service_markup)

    await callback.answer()


@user_router.callback_query(F.data == 'key_selection')
async def process_diagnostics_command(callback):
    await callback.message.edit_text(text=(
        'Ваши выбранные услуги:\n'
        'Подбор под ключ (стоимость 2700р)\n\n'
        'Общая сумма услуг 2700р'
    ),
    reply_markup=service_markup)

    await callback.answer()


@user_router.callback_query(F.data == 'back')
async def process_back_command(callback: CallbackQuery):
    await callback.message.edit_text(
        text=LEXICON_RU['/services'],
        reply_markup=keyboard_info
    )
    await callback.answer()

@user_router.callback_query(F.data == 'submit')
async def process_submit_command(callback):
    await callback.message.edit_text(text=(
        'Ваш заказ направлен исполнителю!\n'
        'С вами свяжутся в течение нескольких часов.\n\n'
        'Спасибо, что воспользовались нашим сервисом!'
    ),
    reply_markup=submit_markup)