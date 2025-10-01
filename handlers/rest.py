from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.ext import ContextTypes
from config.constants import *

order_wallets_state = {}
async def show_limit_orders(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    # await query.answer()

    limit_order_list_message = (
        "Limit Orders (1/1)\n\n"
        f"🟢 BUY Mom (0.02SOL)\n\n"
        "Trigger Price: $0.0001\n"
        "Expires: 6/11/2025, 6:23:46 PM\n\n\n"

        f"🟢 BUY Trump (0.1SOL)\n\n"
        "Trigger Price: $0.0003\n"
        "Expires: 6/14/2025, 6:23:46 PM"
    )

    # Show trading options
    keyboard = [
        [InlineKeyboardButton(f"{CLOSE_ALL_BTN.text}", callback_data=CLOSE_ALL_BTN.id)],
        [InlineKeyboardButton(f"{BACK_BTN.text}", callback_data="dashboard")]
    ]

    reply_markup = InlineKeyboardMarkup(keyboard)

    # Handle both command messages and callback queries
    if update.callback_query:
        query = update.callback_query
        await query.edit_message_text(limit_order_list_message, reply_markup=reply_markup)
    else:
        await update.message.reply_text(limit_order_list_message, reply_markup=reply_markup)


async def show_assets(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    
    assets_list_message = (
        "Wallets\n\n"
        f"👉 Ethereum Wallet: {DEFAULT_ETHEREUM_WALLET}\n"
        "• 0.00 ETH\n\n"
        f"👉 Binance Wallet: {DEFAULT_BINANCE_WALLET}\n"
        "• 0.00 ETH\n\n"
        f"👉 Solana Wallet: {DEFAULT_SOLANA_WALLET}\n"
        "• 0.00 SOL ($—)\n"
        f"🟢 BUY Mom (0.02SOL)\n\n"
        "View All Holdings PnL\n"
    )

    # Show trading options
    keyboard = [
        [InlineKeyboardButton(f"{REFRESH_BTN.text}", callback_data=REFRESH_BTN.id)],
        [InlineKeyboardButton(f"{BACK_BTN.text}", callback_data="dashboard")]
    ]

    reply_markup = InlineKeyboardMarkup(keyboard)

    # Handle both command messages and callback queries
    if update.callback_query:
        query = update.callback_query
        await query.edit_message_text(assets_list_message, reply_markup=reply_markup)
    else:
        await update.message.reply_text(assets_list_message, reply_markup=reply_markup)

async def show_wallet(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    limit_order_list_message = (
        "Wallets\n\n"
        f"👉 Ethereum Wallet: {DEFAULT_ETHEREUM_WALLET}\n"
        "• 0.00 ETH\n\n"
        f"👉 Binance Wallet: {DEFAULT_BINANCE_WALLET}\n"
        "• 0.00 ETH\n\n"
        f"👉 Solana Wallet: {DEFAULT_SOLANA_WALLET}\n"
        "• 0.00 SOL ($—)\n"
        f"🟢 BUY Mom (0.02SOL)\n\n"
        "View All Holdings PnL\n"
    )

    # Show trading options
    keyboard = [
        [InlineKeyboardButton(f"{BACK_BTN.text}", callback_data="dashboard"), InlineKeyboardButton(f"{REFRESH_BTN.text}", callback_data=REFRESH_BTN.id)],
        [
            InlineKeyboardButton(f"{WALLET1_BTN.text}", callback_data=WALLET1_BTN.id), 
            InlineKeyboardButton(f"{WALLET2_BTN.text}", callback_data=WALLET2_BTN.id), 
            InlineKeyboardButton(f"{WALLET3_BTN.text}", callback_data=WALLET3_BTN.id)
        ],
        [InlineKeyboardButton(f"{ADD_NEW_WALLET.text}", callback_data=ADD_NEW_WALLET.id)],
        [InlineKeyboardButton(f"{WITHDRAW_WALLET.text}", callback_data=WITHDRAW_WALLET.id)]
    ]

    reply_markup = InlineKeyboardMarkup(keyboard)

    # Handle both command messages and callback queries
    if update.callback_query:
        query = update.callback_query
        await query.edit_message_text(limit_order_list_message, reply_markup=reply_markup)
    else:
        await update.message.reply_text(limit_order_list_message, reply_markup=reply_markup)

    