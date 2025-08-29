from telegram import InlineKeyboardButton, InlineKeyboardMarkup

def get_subscription_options_keyboard():
    """Cria um teclado inline com opções de planos de assinatura."""
    # O callback_data é um dado que o bot recebe quando o botão é clicado.
    # Você pode usar esse dado para identificar a ação do usuário.
    button_monthly = InlineKeyboardButton("Mensal - R$ 9,90", callback_data="subscribe_monthly")
    button_yearly = InlineKeyboardButton("Anual - R$ 99,90", callback_data="subscribe_yearly")

    # Define o layout do teclado.
    keyboard = [[button_monthly], [button_yearly]]

    # Retorna o InlineKeyboardMarkup, que é o objeto do teclado.
    return InlineKeyboardMarkup(keyboard)