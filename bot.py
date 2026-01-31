import random
import sqlite3
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, ContextTypes

# --- DATABASE SETUP ---
conn = sqlite3.connect("/mnt/data/easyearnify.db")  # Railway persistent path
c = conn.cursor()
c.execute("""CREATE TABLE IF NOT EXISTS users(
            user_id INTEGER PRIMARY KEY,
            username TEXT,
            points REAL DEFAULT 0,
            tasks_completed INTEGER DEFAULT 0,
            invites INTEGER DEFAULT 0
            )""")
conn.commit()

# --- CONSTANTS ---
CHANNELS = [
    "https://t.me/incomelooops",
    "https://t.me/reviewworklive",
    "https://t.me/earnbyrealbotnow"
]

TASKS = [
    "https://web.earnbox.net/h5/#/?salt=E2psxuKVMn",
    "https://www.effectivegatecpm.com/u39c97tf?key=311b89465707b46bd5a609ac8ff9466c",
    "https://web.cashin.life/?salt=ltZV7TKeyz",
    "https://r.navi.com/7NFTJB",
    "https://www.effectivegatecpm.com/u39c97tf?key=311b89465707b46bd5a609ac8ff9466c"
]

MAX_DAILY_TASKS = 5
MIN_WITHDRAW = 50.0
REFERRAL_PERCENT = 0.10
