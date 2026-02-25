from hummingbot.client.config.config_var import ConfigVar
from decimal import Decimal

CENTRALIZED = False
EXAMPLE_PAIR = "BTC-USDT"
DEFAULT_FEES = [Decimal("0.0002"), Decimal("0.0005")]

class GRVTPerpetualConfigMap:
    grvt_perpetual_api_key = ConfigVar(
        key="grvt_perpetual_api_key",
        prompt="Enter your GRVT API key >>> ",
        is_secure=True,
        is_connect_key=True
    )
    grvt_perpetual_api_secret = ConfigVar(
        key="grvt_perpetual_api_secret",
        prompt="Enter your GRVT API secret >>> ",
        is_secure=True,
        is_connect_key=True
    )

KEYS = GRVTPerpetualConfigMap