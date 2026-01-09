# Binance Trading Bot Implementation Plan

## 1. Project Setup
- [ ] Initialize project environment.
- [ ] Create `requirements.txt` with dependencies (`python-binance`, `python-dotenv`, `rich`).
- [ ] Create `.env.example` for API credentials.

## 2. Core Logic (`bot.py`)
- [ ] Implement `BasicBot` class structure.
- [ ] Initialize `binance.Client` with testnet configuration.
- [ ] Implement `place_order` method for Market and Limit orders (Buy/Sell).
- [ ] Implement error handling using `try-except` blocks around API calls.
- [ ] Implement support for Futures trading specifically (`USDT-M`).

## 3. Command Line Interface (`main.py`)
- [ ] Create a robust CLI loop using `rich` for better visualization.
- [ ] Options to:
    - Check Connection/Balance.
    - Place Buy/Sell Order (Market/Limit).
    - Get Order Status.
    - Exit.
- [ ] Input validation (e.g., price > 0, quantity > 0).

## 4. Logging & Configuration (`logger.py`, `config.py`)
- [ ] set up `logging` to output to both console and a file `trading_bot.log`.
- [ ] Load environment variables securely.

## 5. Documentation
- [ ] `README.md` with instructions on how to get API keys, usage, and examples.

## 6. Verification
- [ ] Verify code syntax and structure.
- [ ] Instructions for the user to test with their credentials.
