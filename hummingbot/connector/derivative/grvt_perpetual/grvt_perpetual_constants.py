from hummingbot.core.api_throttler.data_types import RateLimit

EXCHANGE_NAME = "grvt_perpetual"
DEFAULT_DOMAIN = "mainnet"

# API Base URLs
REST_URL = "https://api.grvt.io/v1"
WSS_URL = "wss://api.grvt.io/v1/ws"

# Endpoint Paths
INSTRUMENTS_URL = "/market/instruments"
ORDERBOOK_URL = "/market/orderbook"
ORDER_URL = "/order"
ACCOUNT_URL = "/account"

# Rate Limits
RATE_LIMITS = [
    RateLimit(limit_id=REST_URL, limit=100, time_interval=1)
]
