# bot-recommender/firebase_setup.py

import firebase_admin
from firebase_admin import credentials, firestore

# Initialize Firebase Admin SDK
cred = credentials.Certificate("botify-409-key.json")  # Make sure this path is correct
firebase_admin.initialize_app(cred)
db = firestore.client()

# Sample bot data
bots = [
    {
        "id": "1",
        "name": "@YandexTranslate",
        "description": "Translates messages to other languages",
        "rating": 4.5,
        "link": "t.me/YandexTranslate",
        "categories": ["translation", "utilities"],
        "tips": "Say 'translate to Spanish: Hello' to translate."
    },
    {
        "id": "2",
        "name": "@SkeddyBot",
        "description": "Sets reminders for tasks",
        "rating": 4.8,
        "link": "t.me/SkeddyBot",
        "categories": ["productivity", "utilities"],
        "tips": "Say 'remind me at 5pm' to set a reminder."
    },
    {
        "id": "3",
        "name": "@TodoBot",
        "description": "Manages to-do lists",
        "rating": 4.3,
        "link": "t.me/TodoBot",
        "categories": ["productivity"],
        "tips": "Say '/add Buy groceries' to add a task."
    },
    {
        "id": "4",
        "name": "@Gamee",
        "description": "Play games in Telegram",
        "rating": 4.7,
        "link": "t.me/Gamee",
        "categories": ["gaming", "entertainment"],
        "tips": "Say '/start' to see game options."
    },
    {
        "id": "5",
        "name": "@IFTTT",
        "description": "Automates tasks with applets",
        "rating": 4.4,
        "link": "t.me/IFTTT",
        "categories": ["automation", "productivity"],
        "tips": "Say '/connect' to link services."
    },
    {
        "id": "6",
        "name": "@ZoomBot",
        "description": "Schedules Zoom meetings",
        "rating": 4.2,
        "link": "t.me/ZoomBot",
        "categories": ["productivity", "communication"],
        "tips": "Say '/schedule' to create a meeting."
    },
    {
        "id": "7",
        "name": "@PollBot",
        "description": "Creates polls for groups",
        "rating": 4.6,
        "link": "t.me/PollBot",
        "categories": ["utilities", "communication"],
        "tips": "Say '/poll What’s for lunch?' to create a poll."
    },
    {
        "id": "8",
        "name": "@StickerBot",
        "description": "Finds and creates stickers",
        "rating": 4.3,
        "link": "t.me/StickerBot",
        "categories": ["entertainment", "utilities"],
        "tips": "Say '/find Happy' to search stickers."
    },
    {
        "id": "9",
        "name": "@WeatherBot",
        "description": "Provides weather updates",
        "rating": 4.5,
        "link": "t.me/WeatherBot",
        "categories": ["utilities"],
        "tips": "Say 'Weather in Delhi' to get updates."
    },
    {
        "id": "10",
        "name": "@InvoiceBot",
        "description": "Generates invoices for businesses",
        "rating": 4.1,
        "link": "t.me/InvoiceBot",
        "categories": ["productivity", "business"],
        "tips": "Say '/create' to start an invoice."
    }
]

# Add to Firestore
for bot in bots:
    db.collection("bots").document(bot["id"]).set(bot)

print("Bots added to Firestore.")
