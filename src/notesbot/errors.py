from aiogram import Router


root = Router(name="root_router")

class UserNotFound(Exception):
    pass

class UserExists(Exception):
    pass

# TODO: дописать обработчики общих ошибок