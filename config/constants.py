from dataclasses import dataclass
from enum import StrEnum, Enum

class Currency(StrEnum):
    SOL = "SOL"
    ETH = "ETH"
    BNB = "BNB"

class OrderType(StrEnum):
    Buy = "BUY"
    Sell = "SELL"

@dataclass(frozen=True)  # frozen=True makes the dataclass immutable
class Button:
    text: str
    id: str

@dataclass(frozen=True)
class Token:
    address: str
    name: str
    price: float
    market_cap: float
    liquidity: float

@dataclass(frozen=True)
class OrderParam:
    token_amount: float
    wallet_address: str
    network: Currency
    slippage: float
    expire_time: int
    trigger_price: float
    trigger_marketcap: float



CREATE_WALLET_BTN = Button(text = "🪙 Create Wallet", id = "create_wallet")
LINK_WALLET_BTN = Button(text="🔗 Link TheThing Account", id = "link_account")

BACK_BTN = Button(text="🔙 Back", id = "back")
REFRESH_BTN = Button(text="🔄 Refresh", id = "refresh")

BUY_BTN = Button(text="💸 Buy", id = "buy")
SELL_BTN = Button(text="💸 Sell", id = "sell")
LIMIT_ORDERS_BTN = Button(text="📉 Limit Orders", id = "limit_orders")
ASSETS_BTN = Button(text="📊 Assets", id = "assets")
WALLET_BTN = Button(text="💼 Wallet", id = "wallet")
CONVERT_BTN = Button(text="🔄 Convert", id = "convert")

MARKET_ORDER_BTN = Button(text="💰 Market", id = "market_order")
LIMIT_ORDER_BTN = Button(text="💰 Limit", id = "limit_order")

WALLET1_BTN = Button(text="Wallet1 (SOL)", id = "wallet1")
WALLET2_BTN = Button(text="Wallet2 (ETH)", id = "wallet2")
WALLET3_BTN = Button(text="Wallet3 (BNB)", id = "wallet3")

AMOUNT_0_1_BTN = Button(text="0.1", id = "amount_0_1")
AMOUNT_0_5_BTN = Button(text="0.5", id = "amount_0_5")
AMOUNT_1_BTN = Button(text="1", id = "amount_1")
AMOUNT_X_BTN = Button(text="X", id = "amount_x")

TP_BTN = Button(text="TP", id = "tp")
SL_BTN = Button(text="SL", id = "sl")
SLIPPAGE_BTN = Button(text="Slippage", id = "slippage")

CLOSE_ALL_BTN = Button(text="x Close All", id="close_all")
EXP_1h_BTN = Button(text="Exp.1h", id = "expire_1_hour")
EXP_6h_BTN = Button(text="Exp.6h", id = "expire_6_hour")
EXP_24h_BTN = Button(text="Exp.24h", id = "expire_24_hour")

TRIGGER_MC_BTN = Button(text="Trigger MarketCap", id="trigger_mc")
TRIGGER_PRICE_BTN = Button(text="Trigger Price", id="trigger_price")

ADD_NEW_WALLET = Button(text="Add new wallet", id="add_new_wallet")
WITHDRAW_WALLET = Button(text="Withdraw", id="withdraw_wallet")

DEFAULT_SLIPPAGE = 10
DEFAULT_SOLANA_WALLET = "3yMFxgGocxxFGngHfdWt5T6HLK2XhXvVLFCT9vZJhHyA"
DEFAULT_ETHEREUM_WALLET = "0xFD7d67585D5988E0F4F1f53654231dd18318F7F5"
DEFAULT_BINANCE_WALLET = "0xFD7d67585D5988E0F4F1f53654231dd18318F7F5"