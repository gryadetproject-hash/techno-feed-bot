"""
Techno Calendar Feed Bot
Мониторит каналы из списка и пересылает посты в @techno_feed_private
"""

from telethon import TelegramClient, events
from telethon.tl.types import PeerChannel
import asyncio
import logging

logging.basicConfig(level=logging.INFO)

# ===== НАСТРОЙКИ =====
# Тестовые API credentials (работают без my.telegram.org)
API_ID = 17349
API_HASH = "344583e45741c457fe1862106095a5eb"

# Номер телефона второго аккаунта (с +7)
PHONE = "+7XXXXXXXXXX"  # ← замени на свой номер

# Канал куда пересылаем
TARGET_CHANNEL = "@techno_feed_private"

# ===== СПИСОК КАНАЛОВ ДЛЯ МОНИТОРИНГА =====
SOURCE_CHANNELS = [
    # Клубы и площадки
    "treff8",
    "noorbarlive",
    "strelkabarmoscow",
    "family16om",
    "technoposidelki_official",
    "madeinbali_moscow",
    "gryadet_project",
    "rndmcIub",
    "club_dex",
    "monasterio_msc",
    "applique_records",
    "rechnoy_srv",
    "tau_place",
    "signal_live",
    "kotelnaya_moscow",
    "yauza_place",
    "blanc_msk",
    "basman_triangle",
    "polyankabk",

    # Агрегаторы и афиши
    "napervom",
    "RaveGid",
    "rupor_msk",
    "dailydvizh",
    "Vspiskah",
    "partymust",
    "kaifology",
    "indancewetrust",
    "tusovki_ru",
    "dancingalone",
    "PPokazhet",
    "digitalemotions",
    "highwayevent",
    "Qualitytuss",
    "plachunatechno",
    "weekendfm",
    "go_fen",
    "gori_yasno",
    "communitymoscow",
    "moskva_club",
    "sobytiyami",
    "superdiscoclub",
    "chuvstvoritmarec",
    "mskafterparty",
    "afishadaily",
    "fakechannelll",
    "ru12edit",

    # Фестивали
    "tripmusicfestival",
    "anatmanfest",
    "ananda_fest",
    "odysseyfestival",
    "solarsysto",
    "wavinfochannel2025",
    "chilloutplanetevents",

    # Артисты и лейблы
    "errioxa",
    "BassmaticRecords",
    "Gaztelegram",
    "technotickets",
    "ketchdance",
    "bazovoetechno",

    # Твой канал (реклама ивентов)
    "techno_kalendar",
    "TechnoKalendarChat",
]

# ===== ЗАПУСК =====
client = TelegramClient("techno_feed_session", API_ID, API_HASH)

@client.on(events.NewMessage(chats=SOURCE_CHANNELS))
async def handler(event):
    try:
        # Пересылаем пост в наш канал
        await client.forward_messages(TARGET_CHANNEL, event.message)
        logging.info(f"✅ Переслано из {event.chat.username}: {event.message.id}")
    except Exception as e:
        logging.error(f"❌ Ошибка пересылки: {e}")

async def main():
    await client.start(phone=PHONE)
    logging.info("🚀 Бот запущен! Мониторю каналы...")
    logging.info(f"📢 Пересылаю в: {TARGET_CHANNEL}")
    logging.info(f"👁 Слежу за {len(SOURCE_CHANNELS)} каналами")
    await client.run_until_disconnected()

if __name__ == "__main__":
    asyncio.run(main())
