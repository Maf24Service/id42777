Шаг 2: Код скрипта (Python)

Я написал для тебя готовый скрипт на библиотеке Telethon. Он подключается к Telegram и каждые 4.5 минуты отправляет серверу сигнал о том, что ты в сети (Telegram считает пользователя оффлайн после 5 минут неактивности).

import asyncio
from telethon import TelegramClient
from telethon.tl.functions.account import UpdateStatusRequest

# Вставь сюда свои данные, полученные на Шаге 1
API_ID = 35570667  # Замени на свой api_id (без кавычек)
API_HASH = 'a650c2a0a1a1f58eb4be64bd74c111dd'  # Замени на свой api_hash (в кавычках)

async def main():
    # Создаем клиента Telegram
    client = TelegramClient('online_session', API_ID, API_HASH)
    await client.start()
    print("Юзербот успешно запущен и держит аккаунт в сети!")

    try:
        while True:
            # Отправляем запрос, что мы "в сети"
            await client(UpdateStatusRequest(offline=False))
            # Спим 270 секунд (4.5 минуты) перед следующим обновлением
            await asyncio.sleep(270)
    except KeyboardInterrupt:
        print("Работа юзербота остановлена.")
    finally:
        await client.disconnect()

if __name__ == '__main__':
    asyncio.run(main())

