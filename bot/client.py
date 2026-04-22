import hmac
import hashlib
import time
import requests
from urllib.parse import urlencode

class SimpleBinanceClient:
    def __init__(self, key, secret):
        self.key = key
        self.secret = secret
        self.base_url = "https://testnet.binancefuture.com"

    def make_request(self, method, endpoint, params=None):
        if params is None:
            params = {}
            
        url = self.base_url + endpoint
        
        # Add timestamp
        params['timestamp'] = int(time.time() * 1000)
        
        # Create signature string
        query_string = urlencode(params)
        signature = hmac.new(
            self.secret.encode('utf-8'),
            query_string.encode('utf-8'),
            hashlib.sha256
        ).hexdigest()
        
        params['signature'] = signature
        headers = {'X-MBX-APIKEY': self.key}
        
        # Send request
        response = requests.request(method, url, headers=headers, params=params)
        return response
