import logging
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

# লগিং সেটআপ (সমস্যা হলে তা দেখার জন্য)
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s", level=logging.INFO
)
logger = logging.getLogger(__name__)

# --- আপনার ডেটাবেস (ধাপ ২ থেকে পাওয়া) ---
# এখানে 'start_code' এবং 'telegram_file_id' ম্যাপ করতে হবে
# আপনি এই লিস্টটি যত খুশি বড় করতে পারেন
FILE_MAP = {
    # উদাহরণ:
    "op_sub_1_720": "AAMCBQDkAgEAAYNpOTM1XSsOspwQWtttXKtRgBCmpyBCVQcAY8CBVU6nYuH-4hAgB20AA2Ye",
    "op_sub_1_1080": "AAMCBQDkAgEAAYypQSEGAwypyvGuSjTf7zjKTN2ZrwMsfWc4NgBCmpyBCVQcANkCnB7cDwEaB20AA2Ye",
        # ... আপনার সব এপিসোড এখানে যোগ করুন
}

# /start কমান্ড হ্যান্ডেল করার ফাংশন
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    user = update.effective_user
    # /start কমান্ডের পরের অংশটুকু (payload) বের করা
    # যেমন: /start op_sub_1_720
    payload = " ".join(context.args)

    if payload in FILE_MAP:
        file_id = FILE_MAP[payload]
        await update.message.reply_text("⏳ Loading your file... Please wait.")
        try:
            # ফাইলটি file_id ব্যবহার করে পাঠানো হচ্ছে
            await context.bot.send_video(
                chat_id=user.id,
                video=file_id,
                caption=f"Your requested file: {payload}"
            )
        except Exception as e:
            logger.error(f"Problem sending files: {e}")
            await update.message.reply_text(f"Sorry, there was a problem sending the file.")
    else:
        # যদি কোনো কোড ছাড়া শুধু /start ক্লিক করে
        await update.message.reply_html(
            rf"Welcome, {user.mention_html()}!",
            reply_markup=None,
        )

def main() -> None:
    # --- এখানে আপনার বট টোকেন দিন (ধাপ ১ থেকে পাওয়া) ---
    TOKEN = "8180969272:AAGF-mqgOe6acZ_dXNKbA9SibXX4eGU8xi8"
    
    application = Application.builder().token(TOKEN).build()

    # /start কমান্ড হ্যান্ডলার যোগ করা
    application.add_handler(CommandHandler("start", start))

    print("বট চালু হয়েছে...")
    # বট চালু করুন
    application.run_polling()

if __name__ == "__main__":
    main()