import asyncio
from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.ext import ContextTypes
from handlers.dashboard import dashboard_inline
from config.constants import CREATE_WALLET_BTN, LINK_WALLET_BTN, BACK_BTN, REFRESH_BTN

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    # Welcome message with options
    welcome_message = "Welcome to your trading bot! Please choose an option:"
    
    # Buttons
    keyboard = [
        [InlineKeyboardButton(f"{CREATE_WALLET_BTN.text}", callback_data="main_dashboard")],
        [InlineKeyboardButton(f"{LINK_WALLET_BTN.text}", url="https://example.com/link-account")],
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await update.message.reply_text(welcome_message, reply_markup=reply_markup)

def common_buttons(back_callback: str) -> list:
    """
    Generate common buttons for Back and Refresh actions.
    
    Args:
        back_callback (str): The callback data for the back button
        
    Returns:
        list: List of button rows for the keyboard markup
    """
    return [
        [InlineKeyboardButton(f"🔙 {BACK_BTN}", callback_data=back_callback)],
        [InlineKeyboardButton(f"🔄 {REFRESH_BTN}", callback_data="refresh")]
    ]

async def back_to_dashboard(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    query = update.callback_query
    await query.answer()

    # Redirect to dashboard
    await query.edit_message_text(
        "Welcome back to your dashboard!",
        reply_markup=dashboard_inline()
    )

async def refresh_panel(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """
    Refresh the current panel by re-sending its content.
    Uses the stored panel function from context to redisplay the current view.
    
    Args:
        update (Update): The update object containing the callback query
        context (ContextTypes.DEFAULT_TYPE): The context object for the bot
    """
    query = update.callback_query
    await query.answer()

    # Re-send the current panel's content
    if "current_panel" in context.user_data:
        panel_function = context.user_data["current_panel"]
        await panel_function(update, context)

async def warning_panel(update: Update, context: ContextTypes.DEFAULT_TYPE, txt: str) -> None:
    """
    Display a temporary warning message to the user.
    Shows the message for 2 seconds and then automatically deletes it.
    
    Args:
        update (Update): The update object containing the callback query
        context (ContextTypes.DEFAULT_TYPE): The context object for the bot
        txt (str): The warning message to display
    """
    order_message = f"⚠️ {txt}"

    sent_message = await context.bot.send_message(
        chat_id=update.effective_chat.id,
        text = order_message
    )

    # Wait for 2 seconds
    await asyncio.sleep(2)

    # Delete the message
    await context.bot.delete_message(
        chat_id=update.effective_chat.id,
        message_id=sent_message.message_id
    )