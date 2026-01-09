# Simplified Binance Trading Bot (Testnet)

This project is a Python-based trading bot for the Binance Futures Testnet (USDT-M), developed as part of a technical assessment.

## Features
- **Connectivity**: Connects to Binance Futures Testnet.
- **Trading**: Place Market and Limit orders (Buy/Sell).
- **Interactive CLI**: Rich terminal interface for easy interaction.
- **Robust Logging**: Records all activities and errors to `trading.log`.
- **Safety**: Uses environment variables for credentials.

## Prerequisites
- Python 3.8+
- A Binance Testnet Account (Register at [testnet.binancefuture.com](https://testnet.binancefuture.com/en/futures/))

## Installation

1. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Configure Credentials**
   - Rename `.env.example` to `.env`:
     ```bash
     mv .env.example .env
     ```
   - Edit `.env` and add your **Testnet** API Key and Secret.
   
   ```env
   BINANCE_API_KEY=your_key_here
   BINANCE_API_SECRET=your_secret_here
   ```

## Usage

Run the bot interface:
```bash
python main.py
```

### Menu Options
1. **Check Balance**: View your USDT Futures wallet balance.
2. **Place Order**: Interactive wizard to place Market or Limit orders.
3. **Check Order Status**: Get details of a specific order ID.
4. **Exit**: Close the application.

## Simulation Mode
If your Binance Testnet keys are not verified (common for new accounts), the bot will automatically detect the restriction and offer **Simulation Mode**. 
- Type `y` when prompted to enter this mode.
- It mocks API responses (Balance, Order Placement) so you can verify the bot's logic and user interface/interactions without active credentials.
- All actions are still logged to `trading.log` for review.

## Structure
- `main.py`: CLI entry point and user interaction logic.
- `bot.py`: `BasicBot` class handling API interactions.
- `utils.py`: Logging configuration.
- `requirements.txt`: Project dependencies.

## Technical Details
- **Library**: `python-binance` for robust API wrapper support (Futures).
- **Async/Sync**: Uses synchronous calls for simplicity and strict ordering of steps in this CLI tool, though the library supports async.
- **Error Handling**: Comprehensive `try-except` blocks catch API and Network errors.

## Disclaimer
This is for **TESTNET** use only. Do not use with real funds unless you fully understand the risks and have switched configurations to the production environment.
