from bot.client import SimpleBinanceClient
from bot.logging_config import logger

def place_order(key, secret, symbol, side, type, quantity, price=None):
    client = SimpleBinanceClient(key, secret)
    
    params = {
        'symbol': symbol,
        'side': side,
        'type': type,
        'quantity': quantity
    }
    
    if type == 'LIMIT':
        params['price'] = price
        params['timeInForce'] = 'GTC'
        
    logger.info(f"Sending order request: {params}")
    
    try:
        response = client.make_request('POST', '/fapi/v1/order', params)
        data = response.json()
        
        if response.status_code == 200:
            logger.info(f"Success! Response: {data}")
            return True, data
        else:
            logger.info(f"Failed! Error: {data}")
            return False, data
            
    except Exception as e:
        logger.info(f"Network error: {str(e)}")
        return False, str(e)
