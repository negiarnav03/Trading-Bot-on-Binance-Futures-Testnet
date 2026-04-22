import argparse
import os
from bot.validators import validate_input
from bot.orders import place_order

def main():
    parser = argparse.ArgumentParser(description="Basic Binance Testnet Bot")
    parser.add_argument("--symbol", required=True, help="Coin symbol e.g., BTCUSDT")
    parser.add_argument("--side", required=True, help="BUY or SELL")
    parser.add_argument("--type", required=True, help="MARKET or LIMIT")
    parser.add_argument("--quantity", required=True, type=float, help="Amount to buy/sell")
    parser.add_argument("--price", type=float, help="Price for LIMIT orders")
    
    args = parser.parse_args()
    
    # Check if input is valid
    if not validate_input(args.symbol, args.side, args.type, args.quantity, args.price):
        return

    # Print summary
    print(f"\n--- Order Summary ---")
    print(f"Symbol: {args.symbol}")
    print(f"Side: {args.side}")
    print(f"Type: {args.type}")
    print(f"Quantity: {args.quantity}")
    if args.price:
        print(f"Price: {args.price}")
    print("---------------------\n")

    # Get keys from environment variables (student assuming they are set in terminal)
    api_key = os.environ.get("BINANCE_API_KEY")
    api_secret = os.environ.get("BINANCE_API_SECRET")
    
    if not api_key or not api_secret:
        print("Error: BINANCE_API_KEY or BINANCE_API_SECRET is missing from environment variables.")
        print("Please export them in your terminal before running.")
        return

    print("Sending order to Binance...")
    success, data = place_order(
        api_key, 
        api_secret, 
        args.symbol, 
        args.side, 
        args.type, 
        args.quantity, 
        args.price
    )
    
    if success:
        print("\nOrder placed successfully!")
        print(f"Order ID: {data.get('orderId')}")
        print(f"Status: {data.get('status')}")
        print(f"Executed Qty: {data.get('executedQty')}")
        print(f"Avg Price: {data.get('avgPrice')}")
    else:
        print("\nOrder failed!")
        print(f"Details: {data}")
        
    print("\nLogs have been written to bot.log")

if __name__ == "__main__":
    main()
