import asyncio
from telegram import BotCommand
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, MessageHandler, filters
from config.settings import API_TOKEN
from handlers.commands import refresh_panel, start
from handlers.dashboard import main_dashboard
from handlers.buy_sell import buy_panel_click, buy_sell_input, market_order_click, process_token_address
from config.constants import *
from handlers.rest import show_assets, show_limit_orders, show_wallet

async def set_commands(application):
    """
    Set up the bot commands that will be available in the Telegram interface.
    
    Args:
        application: The Telegram bot application instance
    """
    commands = [
        BotCommand("start", "Get started with The Thing"),
        BotCommand("home", "Go to the main menu"),
        BotCommand("limit_order", "Access your Limit order list"),
        BotCommand("wallet", "Show your all wallet addresses"),
    ]
    await application.bot.set_my_commands(commands)
    
def main():
    """
    Main entry point for the Telegram bot application.
    Initializes the bot, sets up command handlers, and starts the application.
    """
    # Create the application, set post_init to set_commands
    application = Application.builder().token(API_TOKEN).post_init(set_commands).build()

    # Add handlers
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("home", main_dashboard))
    application.add_handler(CommandHandler("limit_orders", show_limit_orders))
    application.add_handler(CommandHandler("assets", show_assets))
    application.add_handler(CommandHandler("wallet", show_wallet))
    application.add_handler(CallbackQueryHandler(main_dashboard, pattern="^(main_dashboard|dashboard)$"))
    application.add_handler(CallbackQueryHandler(show_limit_orders, pattern=f"^{LIMIT_ORDERS_BTN.id}$"))
    application.add_handler(CallbackQueryHandler(show_assets, pattern=f"^{ASSETS_BTN.id}$"))
    application.add_handler(CallbackQueryHandler(show_wallet, pattern=f"^{WALLET_BTN.id}$"))
    application.add_handler(CallbackQueryHandler(buy_sell_input, pattern=f"^({BUY_BTN.id}|{SELL_BTN.id}|{LIMIT_ORDERS_BTN.id}|{AMOUNT_X_BTN.id}|{SLIPPAGE_BTN.id}|{TRIGGER_MC_BTN.id}|{TRIGGER_PRICE_BTN.id})$"))
    application.add_handler(CallbackQueryHandler(market_order_click, pattern=f"^({MARKET_ORDER_BTN.id}|{LIMIT_ORDER_BTN.id})$"))
    application.add_handler(CallbackQueryHandler(buy_panel_click))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, process_token_address))
    # application.add_handler(CallbackQueryHandler(main_dashboard, pattern="^dashboard$"))
    application.add_handler(CallbackQueryHandler(refresh_panel, pattern="^refresh$"))

    # Run the bot
    application.run_polling()

if __name__ == "__main__":
    main()

