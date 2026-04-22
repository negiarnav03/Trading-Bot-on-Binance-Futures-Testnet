

## How to setup

1. Install the requirements:
```
pip install -r requirements.txt
```

2. Export your Testnet API keys in your terminal:
```
export BINANCE_API_KEY="your_key"
export BINANCE_API_SECRET="your_secret"
```

## How to run

To place a **MARKET** order:
```bash
python3 cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.01
```

To place a **LIMIT** order (notice the extra `--price` argument):
```bash
python3 cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.01 --price 65000.0
```

Errors and responses will be saved in `bot.log`.
