from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.ext import ContextTypes
from config.constants import *

def dashboard_inline() -> InlineKeyboardMarkup:
    """
    Create the keyboard layout for the main dashboard.
    Includes buttons for Buy, Sell, Limit Orders, Assets, Wallet, and Convert operations.
    
    Returns:
        InlineKeyboardMarkup: The keyboard markup containing all dashboard buttons
    """
    keyboard = [
        [InlineKeyboardButton(f"{BUY_BTN.text}", callback_data=BUY_BTN.id), InlineKeyboardButton(f"{SELL_BTN.text}", callback_data=SELL_BTN.id)],
        [InlineKeyboardButton(f"{LIMIT_ORDERS_BTN.text}", callback_data=LIMIT_ORDERS_BTN.id)],
        [InlineKeyboardButton(f"{ASSETS_BTN.text}", callback_data=ASSETS_BTN.id)],
        [InlineKeyboardButton(f"{WALLET_BTN.text}", callback_data=WALLET_BTN.id), InlineKeyboardButton(f"{CONVERT_BTN.text}", callback_data=CONVERT_BTN.id)],
    ]
    return InlineKeyboardMarkup(keyboard)

async def main_dashboard(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    # Display welcome message
    welcome_message = (
        "🐂 Welcome to The Thing!\n\n"
        "🚀 Trade memecoins on Solana, Ethereum, Bianance networks\n\n"
        f"👉 Ethereum Wallet: {DEFAULT_ETHEREUM_WALLET}\n"
        "• 0.00 ETH\n\n"
        f"👉 Binance Wallet: {DEFAULT_BINANCE_WALLET}\n"
        "• 0.00 ETH\n\n"
        f"👉 Solana Wallet: {DEFAULT_SOLANA_WALLET}\n"
        "• 0.00 SOL ($—)\n"
    )

    context.user_data['wallet_address'] = "0x12345678"
    reply_markup = dashboard_inline()

    # Handle both command messages and callback queries
    if update.callback_query:
        query = update.callback_query
        await query.edit_message_text(welcome_message, reply_markup=reply_markup)
    else:
        await update.message.reply_text(welcome_message, reply_markup=reply_markup)

async def show_dashboard(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    query = update.callback_query
    # await query.answer()

    # Send dashboard with buttons
    await query.edit_message_text(
        "Welcome to your dashboard! Choose an option:",
        reply_markup=dashboard_inline()
    )