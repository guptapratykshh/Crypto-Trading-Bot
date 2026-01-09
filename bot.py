import os
from binance.client import Client
from binance.exceptions import BinanceAPIException, BinanceRequestException
from utils import logger
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class BasicBot:
    def __init__(self, api_key=None, api_secret=None, testnet=True, mock=False):
        """
        Initialize the Binance Bot.
        If keys are not provided, tries to load from environment variables.
        :param mock: If True, run in simulation mode without real API calls.
        """
        self.mock = mock
        self.api_key = api_key or os.getenv('BINANCE_API_KEY')
        self.api_secret = api_secret or os.getenv('BINANCE_API_SECRET')
        self.testnet = testnet
        
        if self.mock:
            logger.info("Initializing BasicBot in SIMULATION MODE")
            self.client = None
            return

        if not self.api_key or not self.api_secret:
            logger.error("API credentials missing.")
            raise ValueError("API Key and Secret are required. Please check your .env file.")

        logger.info(f"Initializing BasicBot (Testnet={testnet})")
        
        try:
            self.client = Client(self.api_key, self.api_secret, testnet=self.testnet)
            # Verify connectivity (using Futures API)
            self.client.futures_ping()
            logger.info("Successfully connected to Binance Futures Testnet.")
        except Exception as e:
            logger.critical(f"Failed to connect to Binance: {str(e)}")
            raise e

    def get_account_info(self):
        """Fetch account balance/details for USDT Futures"""
        if self.mock:
             logger.info("[SIMULATION] Fetching account info")
             return {
                 'asset': 'USDT',
                 'walletBalance': '10000.00',
                 'unrealizedProfit': '50.00',
                 'availableBalance': '9500.00'
             }

        try:
            info = self.client.futures_account()
            # Filter for USDT balance
            usdt_balance = next((asset for asset in info['assets'] if asset['asset'] == 'USDT'), None)
            logger.info("Fetched account info successfully.")
            return usdt_balance
        except BinanceAPIException as e:
            logger.error(f"API Error in get_account_info: {e}")
            return None
        except Exception as e:
            logger.error(f"Error in get_account_info: {str(e)}")
            return None

    def place_order(self, symbol, side, order_type, quantity, price=None, time_in_force='GTC'):
        """
        Place an order on Binance Futures.
        
        :param symbol: Trading pair, e.g., 'BTCUSDT'
        :param side: 'BUY' or 'SELL'
        :param order_type: 'MARKET' or 'LIMIT' (or 'STOP_LOSS', etc.)
        :param quantity: Amount to buy/sell
        :param price: Price for LIMIT orders (ignored for MARKET)
        :param time_in_force: Time in force policy (default GTC)
        """
        try:
            logger.info(f"Attempting to place order: {side} {quantity} {symbol} @ {order_type} {price if price else 'Market'}")
            
            if self.mock:
                import random
                mock_order_id = random.randint(100000, 999999)
                logger.info(f"[SIMULATION] Order placed successfully: Order ID {mock_order_id}")
                return {
                    'orderId': mock_order_id,
                    'symbol': symbol,
                    'status': 'NEW',
                    'clientOrderId': 'mock_order_123',
                    'price': str(price) if price else '0',
                    'avgPrice': '0.00000',
                    'origQty': str(quantity),
                    'executedQty': '0',
                    'cumQty': '0',
                    'cumQuote': '0',
                    'timeInForce': time_in_force,
                    'type': order_type,
                    'reduceOnly': False,
                    'closePosition': False,
                    'side': side,
                    'positionSide': 'BOTH',
                    'stopPrice': '0',
                    'workingType': 'CONTRACT_PRICE',
                    'priceProtect': False,
                    'origType': order_type,
                    'updateTime': 1234567890
                }

            params = {
                'symbol': symbol,
                'side': side.upper(),
                'type': order_type.upper(),
                'quantity': quantity
            }

            if order_type.upper() == 'LIMIT':
                if not price:
                    raise ValueError("Price is required for LIMIT orders.")
                params['price'] = price
                params['timeInForce'] = time_in_force

            # Execute the order using the Futures API
            order = self.client.futures_create_order(**params)
            
            logger.info(f"Order placed successfully: Order ID {order.get('orderId')}")
            return order

        except BinanceAPIException as e:
            logger.error(f"Binance API Error placing order: {e.status_code} - {e.message}")
            return {"error": f"Binance API Error: {e.message}"}
        except BinanceRequestException as e:
            logger.error(f"Binance Request Error: {e}")
            return {"error": f"Request Error: {e}"}
        except Exception as e:
            logger.error(f"Unexpected error placing order: {str(e)}")
            return {"error": f"Unexpected Error: {str(e)}"}

    def get_order_status(self, symbol, order_id):
        """Check the status of a specific order"""
        if self.mock:
            logger.info(f"[SIMULATION] Retrieved status for order {order_id}: FILLED")
            return {
                'orderId': order_id,
                'symbol': symbol,
                'status': 'FILLED',
                'avgPrice': '50000.00',
                'executedQty': '0.1'
            }

        try:
            status = self.client.futures_get_order(symbol=symbol, orderId=order_id)
            logger.info(f"Retrieved status for order {order_id}: {status.get('status')}")
            return status
        except BinanceAPIException as e:
            logger.error(f"Error fetching order status: {e}")
            return {"error": str(e)}

    def cancel_order(self, symbol, order_id):
        """Cancel a specific order"""
        if self.mock:
             logger.info(f"[SIMULATION] Cancelled order {order_id}")
             return {'orderId': order_id, 'status': 'CANCELED'}

        try:
            result = self.client.futures_cancel_order(symbol=symbol, orderId=order_id)
            logger.info(f"Cancelled order {order_id}")
            return result
        except BinanceAPIException as e:
            logger.error(f"Error cancelling order: {e}")
            return {"error": str(e)}

    def get_ticker_price(self, symbol):
        """Get current price for a symbol"""
        if self.mock:
            return 50000.00
            
        try:
            ticker = self.client.futures_symbol_ticker_price(symbol=symbol)
            return float(ticker['price'])
        except Exception as e:
            logger.error(f"Error fetching price: {e}")
            return None
