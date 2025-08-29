from telegram import KeyboardButton, ReplyKeyboardMarkup

def main_menu_keyboard():
    """Cria um teclado de menu principal com botões de resposta."""
    button_subscribe = KeyboardButton("💰 Assinar")
    button_my_plans = KeyboardButton("📊 Meus Planos")
    button_help = KeyboardButton("❓ Ajuda")

    # Define o layout do teclado.
    # [ [botao1, botao2], [botao3] ] -> cria 2 botões na primeira linha e 1 na segunda.
    keyboard = [[button_subscribe, button_my_plans], [button_help]]

    # Retorna o ReplyKeyboardMarkup, que é o objeto do teclado.
    return ReplyKeyboardMarkup(
        keyboard,
        resize_keyboard=True,
        one_time_keyboard=False,
        input_field_placeholder="Escolha uma opção..."
    )