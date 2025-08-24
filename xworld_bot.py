import requests
from bs4 import BeautifulSoup
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

TOKEN = "8066729831:AAGjzknqXQg_hKVMxjIpZgyWuIkcRMKQd6o"
LIMIT = 5

def _mock_history(username: str):
    return [
        {"date": "2025-08-20 19:21", "rank": "1", "speed": "312 km/h"},
        {"date": "2025-08-19 21:03", "rank": "3", "speed": "298 km/h"},
        {"date": "2025-08-18 18:47", "rank": "2", "speed": "305 km/h"},
        {"date": "2025-08-17 20:10", "rank": "5", "speed": "287 km/h"},
        {"date": "2025-08-16 22:15", "rank": "1", "speed": "315 km/h"},
    ][:LIMIT]

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = (
        "Xin chào!\n"
        "Lệnh:\n"
        "• /lichsu <username> — xem lịch sử cuộc đua (mock data)."
    )
    await update.message.reply_text(text)

async def lichsu(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if len(context.args) == 0:
        await update.message.reply_text("Bạn cần nhập username. Ví dụ: /lichsu player1")
        return

    username = context.args[0]
    await update.message.reply_text(f"Đang lấy dữ liệu cho {username}...")

    history = _mock_history(username)
    if history:
        lines = [f"📜 Lịch sử gần nhất của *{username}* (tối đa {LIMIT} ván):\n"]
        for m in history:
            lines.append(f"📅 {m['date']} | 🏁 Hạng: {m['rank']} | ⚡ Tốc độ: {m['speed']}")
        await update.message.reply_text("\n".join(lines), parse_mode="Markdown")
    else:
        await update.message.reply_text("Không tìm thấy lịch sử nào.")

def main():
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("lichsu", lichsu))
    print("Bot đang chạy...")
    app.run_polling()

if __name__ == "__main__":
    main()
