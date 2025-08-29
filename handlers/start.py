# handlers/start.py
from telegram import Update
from telegram.ext import ContextTypes

# Importa as funções de teclado da sua pasta 'keyboards'
import keyboards

async def start_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Lida com o comando /start."""
    user_name = update.message.from_user.first_name
    welcome_message = f"Olá, {user_name}! Bem-vindo ao bot de assinatura. Escolha uma opção abaixo:"

    # Envia a mensagem com o teclado do menu principal
    await update.message.reply_text(
        text=welcome_message,
        reply_markup=keyboards.reply.main_menu_keyboard()  # Aqui você usa a função do arquivo
    )