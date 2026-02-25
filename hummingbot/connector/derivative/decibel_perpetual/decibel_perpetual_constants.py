from hummingbot.core.data_type.common import OrderType, TradeType

EXCHANGE_NAME = "decibel_perpetual"
REST_URL = "https://api.decibel.trade"
WSS_URL = "wss://api.decibel.trade/ws"

# API Endpoints
ORDER_CREATE_PATH = "/v1/order"
ORDER_CANCEL_PATH = "/v1/order/cancel"
ACCOUNT_BALANCES_PATH = "/v1/account/balances"
POSITIONS_PATH = "/v1/account/positions"
