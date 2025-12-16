from aiogram import Bot, Dispatcher
from aiogram.types import BotCommand

async def set_main_menu(bot):
    main_menu_commands = [
        BotCommand(command='/services',
                   description='Услуги'),
        BotCommand(command='/basket',
                   description='Корзина'),
    ]

    await bot.set_my_commands(main_menu_commands)