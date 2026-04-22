def validate_input(symbol, side, order_type, quantity, price):
    if side not in ['BUY', 'SELL']:
        print("Error: side must be BUY or SELL")
        return False
        
    if order_type not in ['MARKET', 'LIMIT']:
        print("Error: type must be MARKET or LIMIT")
        return False
        
    if float(quantity) <= 0:
        print("Error: quantity must be greater than 0")
        return False
        
    if order_type == 'LIMIT' and price is None:
        print("Error: LIMIT orders need a price")
        return False
        
    return True
