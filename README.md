# Bot Cuaca Telegram Sederhana

Ini adalah bot Telegram sederhana yang dibuat dengan Python.

Bot ini bisa:
* Menjawab perintah `/start` dan `/bantuan`
* Memantulkan pesan teks
* Memberi info cuaca *live* dengan perintah `/cuaca [nama kota]`

## Cara Menjalankan

1.  Clone repositori ini.
2.  Buat virtual environment: `python -m venv venv`
3.  Aktifkan: `venv\Scripts\activate`
4.  Install library: `pip install -r requirements.txt`
5.  Buat file `.env` (salin dari `.env.example` jika ada, atau buat manual).
6.  Isi file `.env` dengan `TOKEN_BOT` dan `API_KEY_CUACA` Anda.
7.  Jalankan bot: `python bot.py`