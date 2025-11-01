from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, filters


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data.clear()
    await update.message.reply_text("👋 Salom! Login nomingizni kiriting (masalan: Muxammaddiyor0331)")


async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_input = update.message.text.strip()

    # LOGIN bosqichi
    if "login" not in context.user_data:
        if user_input == "Muxammaddiyor0331":
            context.user_data["login"] = user_input
            context.user_data["sinf"] = "10-A"
            context.user_data["rahbar"] = "Asatullayeva Hulkaroy"
        else:
            await update.message.reply_text("❌ Bunday login topilmadi. Iltimos, to‘g‘ri kiriting.")
            return

        # Asosiy menyu
        reply_keyboard = [["📋 Sinf ro‘yxati", "📚 Dars jadvallari"]]
        markup = ReplyKeyboardMarkup(reply_keyboard, resize_keyboard=True)
        context.user_data["step"] = "main"

        await update.message.reply_text(
            f"✅ Login qabul qilindi!\nSinf: {context.user_data['sinf']}\nSinf rahbari: {context.user_data['rahbar']}\n\nQuyidagilardan birini tanlang 👇",
            reply_markup=markup
        )
        return

    # MENYU bosqichlari
    step = context.user_data.get("step", "main")

    if step == "main":
        if user_input == "📋 Sinf ro‘yxati":
            # ✅ Yangilangan students ro'yxati
            students = [
                "1. Abdujabborova Marxabon Oybek qizi",
                "2. Abdukarimova Nilufarxon Murodjon qizi",
                "3. Abduvaliyeva Nodiraxon Elbek qizi",
                "4. Absamadov Ro'Zimuxammad Farxodjon o‘g‘li",
                "5. Aminjonov Ne’matillo Axmadullo o‘g‘li",
                "6. Aminjonova Shaxnozaxon Ismoiljon qizi",
                "7. Anvarbekova Moxlaroyim Akromjon qizi",
                "8. Anvarjonova Sarvinozxon Akmaljon qizi",
                "9. Azamjonov Abdulboriy Mirodil o‘g‘li",
                "10. Erkinjonov Azamatjon Javlonbek o‘g‘li",
                "11. Fozilov Muhammadaziz Xayrullo o‘g‘li",
                "12. G‘aniyev Bexruzbek Baxromjonovich",
                "13. G‘ofurjonova Farida Baxodir qizi",
                "14. G‘opurova Nilufar Qudratbek qizi",
                "15. Imomnazarova Jumagul Ixvolidin qizi",
                "16. Kutbidinova Rayonabegim Avazbek qizi",
                "17. Mamutjonov Azizbek Maxmudjon o‘g‘li",
                "18. Maripjonova Gulxayo Sherzod qizi",
                "19. Maxamadaliev Muxamaddiyor Otabek o‘g‘li",
                "20. Maxamatazizova Shodiyonabonu Avazbek qizi",
                "21. Mashrabov Elyorbek Behzod o‘g‘li",
                "22. No’monjonov Joxongir Ravshanbek o‘g‘li",
                "23. Otanazarova Xumoraxon Alijon qizi",
                "24. Raxmatjonova Bibirobiya Muhammad qizi",
                "25. Turg’unboyev Arslonbek Furqatbek o‘g‘li",
                "26. Umaraliyev Bexruzbek Azizbek o‘g‘li",
                "27. Xasanboyeva Munavvar Akbarali qizi",
                "28. Xasanov Dilshodbek Yoqubjon o‘g‘li",
                "29. Xasanov Muxammadumar Azizbek o‘g‘li",
                "30. Xursanbekova Diloromxon Xusanboy qizi",
                "31. Shoxobidinova Malikaxon Sirojiddin qizi"
            ]
            markup = ReplyKeyboardMarkup([["🔙 Ortga"]], resize_keyboard=True)
            context.user_data["step"] = "students"
            await update.message.reply_text("\n".join(students), reply_markup=markup)

        elif user_input == "📚 Dars jadvallari":
            days = [["Dushanba", "Seshanba"], ["Chorshanba", "Payshanba"], ["Juma", "Shanba"], ["🔙 Ortga"]]
            markup = ReplyKeyboardMarkup(days, resize_keyboard=True)
            context.user_data["step"] = "days"
            await update.message.reply_text("📅 Hafta kunini tanlang 👇", reply_markup=markup)
            else:
            await update.message.reply_text("❓ Noma’lum buyruq. Iltimos, menyudan tanlang.")

    elif step == "students":
        if user_input == "🔙 Ortga":
            reply_keyboard = [["📋 Sinf ro‘yxati", "📚 Dars jadvallari"]]
            markup = ReplyKeyboardMarkup(reply_keyboard, resize_keyboard=True)
            context.user_data["step"] = "main"
            await update.message.reply_text("🏠 Asosiy menyu:", reply_markup=markup)

    elif step == "days":
        if user_input == "🔙 Ortga":
            reply_keyboard = [["📋 Sinf ro‘yxati", "📚 Dars jadvallari"]]
            markup = ReplyKeyboardMarkup(reply_keyboard, resize_keyboard=True)
            context.user_data["step"] = "main"
            await update.message.reply_text("🏠 Asosiy menyu:", reply_markup=markup)
        elif user_input in ["Dushanba", "Seshanba", "Chorshanba", "Payshanba", "Juma", "Shanba"]:
            # ✅ Yangilangan darslar jadvali
            darslar = {
                "Dushanba": ["1. Kelajak soati", "2. Fizika", "3. Geografiya", "4. Algebra", "5. Adabiyot"],
                "Seshanba": ["1. Algebra", "2. Ingliz tili", "3. Kimyo", "4. Geografiya", "5. CHQBT"],
                "Chorshanba": ["1. Jismoniy tarbiya", "2. Algebra", "3. Informatika", "4. CHQBT", "5. Rus til", "6. Ona tili"],
                "Payshanba": ["1. Adabiyot", "2. Jaxon tarixi", "3. Biologiya", "4. Rus til (n)", "5. Rus til (n)", "6. Fizika"],
                "Juma": ["1. Geometriya", "2. Ona tili", "3. Jismoniy tarbiya", "4. Huquq", "5. Informatika"],
                "Shanba": ["1. Geometriya", "2. Kimyo", "3. Ingliz tili", "4. O'zbekiston tarixi", "5. Biologiya", "6. Tarbiya"]
            }
            markup = ReplyKeyboardMarkup([["🔙 Ortga"]], resize_keyboard=True)
            context.user_data["step"] = "lessons"
            context.user_data["last_day"] = user_input
            await update.message.reply_text("\n".join(darslar[user_input]), reply_markup=markup)

    elif step == "lessons":
        if user_input == "🔙 Ortga":
            days = [["Dushanba", "Seshanba"], ["Chorshanba", "Payshanba"], ["Juma", "Shanba"], ["🔙 Ortga"]]
            markup = ReplyKeyboardMarkup(days, resize_keyboard=True)
            context.user_data["step"] = "days"
            await update.message.reply_text("📅 Hafta kunini tanlang 👇", reply_markup=markup)

    else:
        await update.message.reply_text("❌ Noma’lum buyruq. /start ni bosib qayta boshlang.")


app = ApplicationBuilder().token("YOUR_BOT_TOKEN_HERE").build()
app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

print("✅ Bot ishga tushdi...")
app.run_polling()