import httpx
from telegram import Update

# Impor library untuk .env
import os
from dotenv import load_dotenv

# Muat variabel dari file .env
load_dotenv()

# Ambil token dari environment
TOKEN_BOT = os.getenv("TOKEN_BOT")
API_KEY_CUACA = os.getenv("API_KEY_CUACA")

# Pastikan bot tidak jalan jika token tidak ada
if not TOKEN_BOT:
    print("Error: TOKEN_BOT tidak ditemukan. Cek file .env Anda.")
    exit()
if not API_KEY_CUACA:
    print("Error: API_KEY_CUACA tidak ditemukan. Cek file .env Anda.")
    exit()
