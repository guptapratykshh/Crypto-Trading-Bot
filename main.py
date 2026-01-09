import sys
from rich.console import Console
from rich.table import Table
from rich.prompt import Prompt, FloatPrompt, IntPrompt, Confirm
from rich.panel import Panel
from rich import print as rprint
from bot import BasicBot
from utils import logger

console = Console()

def display_welcome():
    console.print(Panel.fit("[bold cyan]Binance Futures Trading Bot[/bold cyan]\n[yellow]Testnet Edition[/yellow]", border_style="blue"))

def display_balance(bot):
    with console.status("[bold green]Fetching balance..."):
        balance_info = bot.get_account_info()
    
    if balance_info:
        table = Table(title="Account Balance (USDT-M)")
        table.add_column("Asset", style="cyan")
        table.add_column("Wallet Balance", style="magenta")
        table.add_column("Unrealized PNL", style="green")
        table.add_column("Available Balance", style="yellow")
        
        table.add_row(
            balance_info.get('asset', 'N/A'),
            str(balance_info.get('walletBalance', '0.0')),
            str(balance_info.get('unrealizedProfit', '0.0')), 
            str(balance_info.get('availableBalance', '0.0'))
        )
        console.print(table)
    else:
        console.print("[red]Failed to fetch balance or invalid response.[/red]")

def place_new_order(bot):
    rprint("[bold]Place New Order[/bold]")
    symbol = Prompt.ask("Symbol", default="BTCUSDT")
    side = Prompt.ask("Side", choices=["BUY", "SELL"], default="BUY")
    order_type = Prompt.ask("Type", choices=["MARKET", "LIMIT"], default="MARKET")
    quantity = FloatPrompt.ask("Quantity")
    
    price = None
    if order_type == "LIMIT":
        current_price = bot.get_ticker_price(symbol)
        if current_price:
            rprint(f"Current Market Price: [green]{current_price}[/green]")
        price = FloatPrompt.ask(f"Limit Price")

    if Confirm.ask(f"Confirm {side} {quantity} {symbol} @ {order_type} {price if price else 'Market'}?"):
        with console.status("[bold yellow]Placing order..."):
            result = bot.place_order(symbol, side, order_type, quantity, price)
        
        if "error" in result:
            console.print(f"[bold red]Order Failed:[/bold red] {result['error']}")
        else:
            console.print(Panel(f"[bold green]Order Placed Successfully![/bold green]\nOrder ID: {result.get('orderId', 'N/A')}\nStatus: {result.get('status', 'N/A')}", border_style="green"))
            logger.info(f"User placed order: {result}")
    else:
        console.print("[yellow]Order Cancelled by user.[/yellow]")

def check_order_status(bot):
    symbol = Prompt.ask("Symbol", default="BTCUSDT")
    order_id = IntPrompt.ask("Order ID")
    
    with console.status("[bold blue]Checking status..."):
        status = bot.get_order_status(symbol, order_id)
        
    if "error" in status:
        console.print(f"[bold red]Error:[/bold red] {status['error']}")
    else:
        table = Table(title=f"Order Status: {order_id}")
        table.add_column("Field", style="cyan")
        table.add_column("Value", style="white")
        
        for k, v in status.items():
            table.add_row(str(k), str(v))
        
        console.print(table)

def main():
    display_welcome()
    
    # Initialize Bot
    try:
        # Check if .env is likely properly set
        import os
        api_key = os.getenv("BINANCE_API_KEY")
        
        # If API Key is missing or default placeholder, offer Simulation Mode
        if not api_key or "your_" in api_key:
            console.print("[bold red]Warning: API Keys not found or invalid in environment.[/bold red]")
            if Confirm.ask("Use SIMULATION MODE (Mock Data) to test functionality?"):
                bot = BasicBot(mock=True)
            else:
                console.print("Please configure your .env file or enter keys manually.")
                key = Prompt.ask("API Key", password=True)
                secret = Prompt.ask("API Secret", password=True)
                bot = BasicBot(api_key=key, api_secret=secret)
        else:
            # Keys found, try connecting
            try:
                bot = BasicBot()
            except Exception as e:
                console.print(f"[red]Connection failed: {e}[/red]")
                if Confirm.ask("Switch to SIMULATION MODE?"):
                    bot = BasicBot(mock=True)
                else:
                   raise e
            # Validate permissions immediately
            with console.status("[bold yellow]Validating API permissions..."):
                if not bot.get_account_info():
                    raise Exception("Connected to Testnet but failed to fetch Account Info. Keys might be invalid or permissions restricted (KYC).")
            
    except Exception as e:
        console.print(f"[bold red]Initialization Failed:[/bold red] {e}")
        if Confirm.ask("Your API keys are restricted/invalid. Switch to SIMULATION MODE to demonstrate bot functionality?"):
            bot = BasicBot(mock=True)
        else:
            return

    while True:
        console.print("\n[bold]Main Menu[/bold]")
        console.print("1. Check Balance")
        console.print("2. Place Order")
        console.print("3. Check Order Status")
        console.print("4. Exit")
        
        choice = Prompt.ask("Select an option", choices=["1", "2", "3", "4"])
        
        if choice == "1":
            display_balance(bot)
        elif choice == "2":
            place_new_order(bot)
        elif choice == "3":
            check_order_status(bot)
        elif choice == "4":
            console.print("[green]Goodbye![/green]")
            break

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        console.print("\n[red]Exiting...[/red]")
        sys.exit(0)
