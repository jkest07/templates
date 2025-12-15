import os
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    MessageHandler,
    CallbackQueryHandler,
    ContextTypes,
    filters,
)

TOKEN = "8541675926:AAHPm3Jm6fo-F29G1VHGDApgO7nMF8uaKCc"
PDF_FOLDER = "pdfs"


# ---------------------- UTILIDADES ----------------------
def ensure_pdf_folder():
    if not os.path.exists(PDF_FOLDER):
        os.makedirs(PDF_FOLDER)


# ---------------------- MENÚ PRINCIPAL ----------------------
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("📄 Ver PDFs guardados", callback_data="ver_pdfs")],
        [InlineKeyboardButton("📤 Subir un PDF", callback_data="subir_pdf")],
        [InlineKeyboardButton("❓ Ayuda", callback_data="ayuda")],
    ]

    await update.message.reply_text(
        "👋 Hola Samuel, ¿qué deseas hacer?",
        reply_markup=InlineKeyboardMarkup(keyboard),
    )


# ---------------------- CALLBACK DEL MENÚ ----------------------
async def menu_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    data = query.data

    # ----------- Ver PDFs ----------- #
    if data == "ver_pdfs":
        ensure_pdf_folder()
        archivos = os.listdir(PDF_FOLDER)

        if not archivos:
            await query.edit_message_text("📂 No hay PDFs guardados todavía.")
            return

        texto = "📄 *PDFs disponibles:*\n\n"
        for f in archivos:
            texto += f"• {f}\n"

        await query.edit_message_text(texto, parse_mode="Markdown")

    # ----------- Subir PDF ----------- #
    elif data == "subir_pdf":
        context.user_data["esperando_pdf"] = True
        await query.edit_message_text(
            "📤 Envíame el archivo PDF ahora."
        )

    # ----------- Ayuda ----------- #
    elif data == "ayuda":
        await query.edit_message_text(
            "ℹ *Opciones disponibles:*\n"
            "- Subir PDF\n"
            "- Ver PDFs almacenados\n\n"
            "Este bot funciona sin base de datos y está listo para extenderse.",
            parse_mode="Markdown"
        )


# ---------------------- RECIBIR PDF ----------------------
async def recibir_pdf(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.user_data.get("esperando_pdf"):
        return  # Ignorar si el usuario no dijo que iba a subir un PDF

    archivo = update.message.document

    # Validar tipo
    if archivo.mime_type != "application/pdf":
        await update.message.reply_text("⚠ Solo acepto archivos PDF.")
        return

    ensure_pdf_folder()

    # ✔ Obtener archivo (primero await)
    file = await archivo.get_file()

    ruta = os.path.join(PDF_FOLDER, archivo.file_name)

    # ✔ Descargar archivo correctamente
    await file.download_to_drive(custom_path=ruta)

    context.user_data["esperando_pdf"] = False

    await update.message.reply_text(f"📥 PDF guardado correctamente:\n{archivo.file_name}")


# ---------------------- ARRANCAR BOT ----------------------
def run_bot():
    app = ApplicationBuilder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(menu_callback))
    app.add_handler(MessageHandler(filters.Document.ALL, recibir_pdf))

    print("🤖 Bot ejecutándose…")
    app.run_polling()


if __name__ == "__main__":
    run_bot()
