# main.py

import os
from telegram.ext import Application, CommandHandler

# Importa a função do handler.
# Certifique-se de que o caminho de importação está correto.
from handlers.start import start_command
from dotenv import load_dotenv

load_dotenv()


def main():
    """Inicia o bot."""
    token = os.getenv("TOKEN_BOT")
    if not token:
        raise ValueError("O token do bot não foi encontrado. Verifique o arquivo .env")

    # Cria a aplicação do bot
    application = Application.builder().token(token).build()

    # Adiciona o handler para o comando /start
    application.add_handler(CommandHandler("start", start_command))

    # Inicia o bot
    application.run_polling()

if __name__ == '__main__':
    main()