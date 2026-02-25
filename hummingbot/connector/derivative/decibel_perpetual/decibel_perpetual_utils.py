from hummingbot.client.config.config_var import ConfigVar

CENTRALIZED = True
EXAMPLE_PAIR = "BTC-USDC"

KEYS = {
    "decibel_api_key": ConfigVar(
        key="decibel_api_key",
        prompt="Enter your Decibel Perpetual API key >>> ",
        is_secure=True,
        is_connect_key=True,
    ),
    "decibel_api_secret": ConfigVar(
        key="decibel_api_secret",
        prompt="Enter your Decibel Perpetual API secret >>> ",
        is_secure=True,
        is_connect_key=True,
    ),
}
