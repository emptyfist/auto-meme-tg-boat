from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.ext import ContextTypes
from config.constants import *
from handlers.commands import warning_panel
from api.fetch import token_fetcher
from utils.number import human_format

order_wallets_state = {}
order_amount_state = {}
order_amount_x_state = {}
order_currency_match = {}
exp_limit_state = {}
order_currency = {}  # Changed to dictionary to store currency per user
order_action = {}
order_param = {}
panel_type = {}
panel_message_id = {}  # Store message IDs for each user's panel
input_message_id = {}

async def buy_sell_input(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """
    Handle user input for buy/sell operations.
    Processes different types of inputs based on the button pressed (amount, trigger price, etc.).
    
    Args:
        update (Update): The update object containing the callback query
        context (ContextTypes.DEFAULT_TYPE): The context object for the bot
    """
    query = update.callback_query
    await query.answer()

    button_key = query.data
    user_id = query.from_user.id
    
    order_action[user_id] = button_key

    show_text = ""
    if button_key == AMOUNT_X_BTN.id:
        show_text = "Enter the amount👇🏻"
    elif button_key == TRIGGER_MC_BTN.id:
        show_text = "Enter the trigger marketcap(%)👇🏻"
    elif button_key == TRIGGER_PRICE_BTN.id:
        show_text = "Enter the trigger token price👇🏻"
    elif button_key == SLIPPAGE_BTN.id:
        show_text = "Enter the slippage percenrtage(%)👇🏻"
    elif button_key == BUY_BTN.id:
        panel_message_id[user_id] = None
        panel_type[user_id] = OrderType.Buy
        show_text = "Enter a token address to buy or sell👇🏻"
    elif button_key == SELL_BTN.id:
        panel_message_id[user_id] = None
        panel_type[user_id] = OrderType.Sell
        show_text = "Enter a token address to buy or sell👇🏻"

    input_message_id[user_id] = await context.bot.send_message(
        chat_id=update.effective_chat.id,
        text = show_text
    )

async def buy_panel_click(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """
    Handle button clicks in the buy/sell panel.
    Updates the state based on which button was clicked (wallet selection, amount, expiration time).
    
    Args:
        update (Update): The update object containing the callback query
        context (ContextTypes.DEFAULT_TYPE): The context object for the bot
    """
    query = update.callback_query
    user_id = query.from_user.id
    button_key = query.data
    
    match button_key:
        case WALLET1_BTN.id | WALLET2_BTN.id | WALLET3_BTN.id:
            order_wallets_state[user_id] = {
                WALLET1_BTN.id: False,
                WALLET2_BTN.id: False,
                WALLET3_BTN.id: False
            }
            order_wallets_state[user_id][button_key] = True
            order_currency[user_id] = order_currency_match[user_id][button_key]
        case AMOUNT_0_1_BTN.id | AMOUNT_0_5_BTN.id | AMOUNT_1_BTN.id:
            order_amount_state[user_id] = {
                AMOUNT_0_1_BTN.id: False,
                AMOUNT_0_5_BTN.id: False,
                AMOUNT_1_BTN.id: False
            }
            order_amount_x_state[user_id] = False
            order_amount_state[user_id][button_key] = True
        case EXP_1h_BTN.id | EXP_6h_BTN.id | EXP_24h_BTN.id:
            exp_limit_state[user_id] = {
                EXP_1h_BTN.id: False,
                EXP_6h_BTN.id: False,
                EXP_24h_BTN.id: False,
            }
            exp_limit_state[user_id][button_key] = True
            
    if button_key == AMOUNT_0_1_BTN.id : order_param[user_id]['token_amount'] = 0.1
    elif button_key == AMOUNT_0_5_BTN.id : order_param[user_id]['token_amount'] = 0.5
    elif button_key == AMOUNT_1_BTN.id : order_param[user_id]['token_amount'] = 1
    elif button_key == EXP_1h_BTN.id : order_param[user_id]['expire_time'] = 1
    elif button_key == EXP_6h_BTN.id : order_param[user_id]['expire_time'] = 6
    elif button_key == EXP_24h_BTN.id : order_param[user_id]['expire_time'] = 24

    await buy_sell_panel(update, context)

async def market_order_click(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    query = update.callback_query
    await query.answer()
    user_id = query.from_user.id

    if order_param[user_id]['wallet_address'] == "" or float(order_param[user_id]['token_amount']) == 0:
        await warning_panel(update, context, "Please select wallet or amount")
        return

    order_message = (
        f"🟢 {panel_type[user_id]} Order Created\n\n"
        f"{panel_type[user_id]} {order_param[user_id]['token_amount']} {order_param[user_id]['currency']} MOM\n"
        "Trigger Price: $0.0001\n"
        "Expires: 24h\n\n"
    )

    await context.bot.send_message(
        chat_id=update.effective_chat.id,
        text = order_message
    )

async def buy_sell_panel(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """
    Display and update the buy/sell panel with current token information and order parameters.
    Shows token details, wallet selection, amount options, and order type buttons.
    
    Args:
        update (Update): The update object containing the message or callback query
        context (ContextTypes.DEFAULT_TYPE): The context object for the bot
    """
    if update.message:
        user_id = update.message.from_user.id
    elif update.callback_query:
        query = update.callback_query
        user_id = query.from_user.id
    else:
        return

    if order_wallets_state[user_id][WALLET1_BTN.id] == True: 
        order_param[user_id]['wallet_address'] = DEFAULT_SOLANA_WALLET
        order_param[user_id]['currency'] = "SOL"
    elif order_wallets_state[user_id][WALLET2_BTN.id] == True:
        order_param[user_id]['wallet_address'] = DEFAULT_ETHEREUM_WALLET
        order_param[user_id]['currency'] = "ETH"
    elif order_wallets_state[user_id][WALLET3_BTN.id] == True:
        order_param[user_id]['wallet_address'] = DEFAULT_BINANCE_WALLET
        order_param[user_id]['currency'] = "BNB"
    
    # Display welcome message with token information from backend
    token_name = order_param[user_id].get('token_name', 'Unknown Token')
    token_symbol = order_param[user_id].get('token_symbol', 'UT')
    token_address = order_param[user_id].get('token_address', '')
    token_price = order_param[user_id].get('token_price', 1)
    token_marketcap = order_param[user_id].get('token_marketcap', 0)
    token_volume = order_param[user_id].get('token_volume', 0)
    
    buy_message = (
        f"{panel_type[user_id]} ${token_symbol} | {token_name}\n\n"
        f"Token Address: {token_address}\n"
        f"Price: {token_price}\n"
        f"Market Cap: ${human_format(token_marketcap)}\n"
        f"24h Volume: ${human_format(token_volume)}\n\n"
        f"{order_param[user_id]['token_amount']} {order_param[user_id]['currency']} <> \
            {human_format(float(token_price) * float(order_param[user_id]['token_amount']))}{token_symbol}\n\n"
    )

    # Show trading options
    keyboard = [
        [InlineKeyboardButton(f"{BACK_BTN.text}", callback_data="dashboard"), InlineKeyboardButton(f"{REFRESH_BTN.text}", callback_data="refresh")],
        [
            InlineKeyboardButton(("✅" if order_wallets_state[user_id][WALLET1_BTN.id] else "") + f"{WALLET1_BTN.text}", callback_data=WALLET1_BTN.id), 
            InlineKeyboardButton(("✅" if order_wallets_state[user_id][WALLET2_BTN.id] else "") + f"{WALLET2_BTN.text}", callback_data=WALLET2_BTN.id), 
            InlineKeyboardButton(("✅" if order_wallets_state[user_id][WALLET3_BTN.id] else "") + f"{WALLET3_BTN.text}", callback_data=WALLET3_BTN.id)
        ],
        [
            InlineKeyboardButton(("✅" if order_amount_state[user_id][AMOUNT_0_1_BTN.id] else "") + f"{AMOUNT_0_1_BTN.text}" + f" {order_currency.get(user_id, '')}", callback_data=AMOUNT_0_1_BTN.id), 
            InlineKeyboardButton(("✅" if order_amount_state[user_id][AMOUNT_0_5_BTN.id] else "") + f"{AMOUNT_0_5_BTN.text}" + f" {order_currency.get(user_id, '')}", callback_data=AMOUNT_0_5_BTN.id), 
            InlineKeyboardButton(("✅" if order_amount_state[user_id][AMOUNT_1_BTN.id] else "") + f"{AMOUNT_1_BTN.text}" + f" {order_currency.get(user_id, '')}", callback_data=AMOUNT_1_BTN.id)
        ],
        [
            InlineKeyboardButton(("✅" if order_amount_x_state[user_id] else "") + f"{order_param[user_id]['token_amount'] if order_amount_x_state[user_id] else AMOUNT_X_BTN.text}" + f" {order_currency.get(user_id, '')}", callback_data=AMOUNT_X_BTN.id), 
            InlineKeyboardButton(f"{SLIPPAGE_BTN.text}" + f": Auto({order_param[user_id]['token_slippage']}%)", callback_data=SLIPPAGE_BTN.id)
        ],
        [
            InlineKeyboardButton(f"---------Limit {panel_type[user_id]}---------", callback_data="limit_order_line"), 
        ],
        [
            InlineKeyboardButton(f"{TRIGGER_MC_BTN.text}: (+{ order_param[user_id]['trigger_mc']}%)", callback_data=TRIGGER_MC_BTN.id), 
            InlineKeyboardButton(f"{TRIGGER_PRICE_BTN.text}: ({order_param[user_id]['trigger_price']})", callback_data=TRIGGER_PRICE_BTN.id)
        ],
        [
            InlineKeyboardButton(("✅" if exp_limit_state[user_id][EXP_1h_BTN.id] else "") + f"{EXP_1h_BTN.text}", callback_data=EXP_1h_BTN.id), 
            InlineKeyboardButton(("✅" if exp_limit_state[user_id][EXP_6h_BTN.id] else "") + f"{EXP_6h_BTN.text}", callback_data=EXP_6h_BTN.id), 
            InlineKeyboardButton(("✅" if exp_limit_state[user_id][EXP_24h_BTN.id] else "") + f"{EXP_24h_BTN.text}", callback_data=EXP_24h_BTN.id), 
        ],
        [
            InlineKeyboardButton(f"{MARKET_ORDER_BTN.text}" + f" {panel_type[user_id]}", callback_data=MARKET_ORDER_BTN.id), 
            InlineKeyboardButton(f"{LIMIT_ORDER_BTN.text}" + f" {panel_type[user_id]}", callback_data=LIMIT_ORDER_BTN.id)
        ],
    ]

    reply_markup = InlineKeyboardMarkup(keyboard)
    
    if panel_message_id[user_id] == None:
        # If it's a new message, send it and store the message ID
        sent_message = await update.message.reply_text(buy_message, reply_markup=reply_markup)
        panel_message_id[user_id] = sent_message.message_id
    else:
        await context.bot.edit_message_text(
            chat_id=update.effective_chat.id,
            message_id=panel_message_id[user_id],
            text=buy_message,
            reply_markup=reply_markup
        )

async def process_token_address(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """
    Process the token address input from the user.
    Validates the input, fetches token information, and initializes order parameters.
    
    Args:
        update (Update): The update object containing the message
        context (ContextTypes.DEFAULT_TYPE): The context object for the bot
    """
    data = update.message.text
    user_id = update.message.from_user.id
    
    try:
        if order_action[user_id] == AMOUNT_X_BTN.id or \
            order_action[user_id] == TRIGGER_MC_BTN.id or \
            order_action[user_id] == TRIGGER_PRICE_BTN.id or \
            order_action[user_id] == SLIPPAGE_BTN.id:
            if data.isnumeric() == False:
                raise TypeError("Only number accepted!")
            else:
                if order_action[user_id] == AMOUNT_X_BTN.id:
                    order_amount_state[user_id] = {
                        AMOUNT_0_1_BTN.id: False,
                        AMOUNT_0_5_BTN.id: False,
                        AMOUNT_1_BTN.id: False
                    }
                    order_amount_x_state[user_id] = True
                    order_param[user_id]['token_amount'] = data
                elif order_action[user_id] == SLIPPAGE_BTN.id:
                    order_param[user_id]['token_slippage'] = data
                elif order_action[user_id] == TRIGGER_MC_BTN.id:
                    order_param[user_id]['trigger_mc'] = data
                elif order_action[user_id] == TRIGGER_PRICE_BTN.id:
                    order_param[user_id]['trigger_price'] = data
        else:
            # Initialize order parameters
            order_param[user_id] = {
                "wallet_address": "",
                "network": "",
                "currency": "",
                "expire_time": 0,
                "token_amount": 0,
                "token_slippage": DEFAULT_SLIPPAGE,
                "trigger_mc": 0,
                "trigger_price": 0,
                "expire_time": 0,
                "token_price": 0,
                "token_address": data,  # Store the token address
                "token_name": "",       # Will be populated from backend
                "token_symbol": "",     # Will be populated from backend
                "token_marketcap": 0,
                "token_volume": 0,
            }

            # Fetch token information from backend
            token_info = await token_fetcher.get_token_info(data)
            if token_info:
                extracted_info = extract_token_info(token_info)
                order_param[user_id].update(extracted_info)
            else:
                raise TypeError("Failed to fetch token information!")

            if user_id not in order_wallets_state:
                order_wallets_state[user_id] = {
                    WALLET1_BTN.id: False, 
                    WALLET2_BTN.id: False, 
                    WALLET3_BTN.id: False
                }

            if user_id not in order_amount_state:
                order_amount_state[user_id] = {
                    AMOUNT_0_1_BTN.id: False, 
                    AMOUNT_0_5_BTN.id: False,
                    AMOUNT_1_BTN.id: False
                }

            if user_id not in order_amount_x_state:
                order_amount_x_state[user_id] = False

            if user_id not in order_currency:
                order_currency[user_id] = ""  # Initialize currency for this user

            if user_id not in order_currency_match:
                order_currency_match[user_id] = {
                    WALLET1_BTN.id: Currency.SOL,
                    WALLET2_BTN.id: Currency.ETH,
                    WALLET3_BTN.id: Currency.BNB,
                }

            if user_id not in exp_limit_state:
                exp_limit_state[user_id] = {
                    EXP_1h_BTN.id: False,
                    EXP_6h_BTN.id: False,
                    EXP_24h_BTN.id: False,
                }

    except Exception as e:
        await warning_panel(update, context, str(e))

    await buy_sell_panel(update, context)

def extract_token_info(token_info: dict) -> dict:
    """
    Extract relevant token information from the token_info response.
    
    Args:
        token_info (dict): The token information response from the API
        
    Returns:
        dict: Dictionary containing extracted token information
    """
    try:
        current_info = token_info.get('current_info', {})
        uri = current_info.get('uri', {})
        
        return {
            'token_name': uri.get('name', 'Unknown Token'),
            'token_symbol': uri.get('symbol', 'UT'),
            'token_price': current_info.get('price', 0),
            'token_marketcap': current_info.get('mc', 0),
            'token_volume': current_info.get('vol', 0),
            'token_liquidity': current_info.get('liquidity', 0)
        }
    except Exception as e:
        print(f"Error extracting token info: {str(e)}")
        return {
            'token_name': 'Unknown Token',
            'token_symbol': 'UT',
            'token_price': 0,
            'token_marketcap': 0,
            'token_volume': 0,
            'token_liquidity': 0
        }
