import click
import time
from colorama import init, Fore, Style
from tabulate import tabulate
from bot.client import FuturesClient
from bot.orders import OrderManager
from bot.strategies import StrategyManager
from bot.validators import validate_symbol, validate_side, validate_quantity, validate_price

# Initialize colorama
init(autoreset=True)

class TradingCLI:
    def __init__(self):
        self.client = FuturesClient()
        self.order_manager = OrderManager(self.client)
        self.strategy_manager = StrategyManager(self.order_manager)

    def print_header(self):
        print(Fore.CYAN + Style.BRIGHT + "="*50)
        print(Fore.CYAN + Style.BRIGHT + "   BINANCE FUTURES TESTNET TRADING BOT   ")
        print(Fore.CYAN + Style.BRIGHT + "="*50)

    def get_user_input(self, prompt, validator=None, type_func=str):
        while True:
            try:
                value = type_func(input(Fore.YELLOW + prompt + ": " + Style.RESET_ALL))
                if validator:
                    value = validator(value)
                return value
            except Exception as e:
                print(Fore.RED + f"Invalid input: {e}")

    def view_balance(self):
        print(Fore.CYAN + "\n--- Account Balance ---")
        try:
            balance, available = self.client.get_account_balance('USDT')
            print(f"USDT Balance: {Fore.GREEN}{balance:.2f}")
            print(f"Available:    {Fore.GREEN}{available:.2f}")
        except Exception as e:
            print(Fore.RED + f"Error fetching balance: {e}")

    def place_order_menu(self):
        print(Fore.CYAN + "\n--- Place Order ---")
        print("1. Market Order")
        print("2. Limit Order")
        print("3. Stop-Limit Order")
        print("0. Back")
        
        choice = input("Select order type: ")
        
        if choice == '0': return

        try:
            symbol = self.get_user_input("Symbol (e.g., BTCUSDT)", validate_symbol)
            side = self.get_user_input("Side (BUY/SELL)", validate_side)
            quantity = self.get_user_input("Quantity", validate_quantity, float)

            if choice == '1':
                # Market
                price = self.client.get_current_price(symbol)
                print(f"Current Price: {price}")
                if self.confirm_action(f"Place MARKET {side} {quantity} {symbol}?"):
                    self.order_manager.place_market_order(symbol, side, quantity)
                    print(Fore.GREEN + "Order Placed Successfully!")

            elif choice == '2':
                # Limit
                price = self.get_user_input("Limit Price", validate_price, float)
                if self.confirm_action(f"Place LIMIT {side} {quantity} {symbol} @ {price}?"):
                    self.order_manager.place_limit_order(symbol, side, quantity, price)
                    print(Fore.GREEN + "Order Placed Successfully!")

            elif choice == '3':
                # Stop-Limit
                price = self.get_user_input("Limit Price", validate_price, float)
                stop_price = self.get_user_input("Stop Price", validate_price, float)
                if self.confirm_action(f"Place STOP-LIMIT {side} {quantity} {symbol} @ {price} (Stop: {stop_price})?"):
                    self.order_manager.place_stop_limit_order(symbol, side, quantity, price, stop_price)
                    print(Fore.GREEN + "Order Placed Successfully!")

        except Exception as e:
            print(Fore.RED + f"Order Failed: {e}")

    def view_open_orders(self):
        print(Fore.CYAN + "\n--- Open Orders ---")
        symbol = self.get_user_input("Symbol (e.g., BTCUSDT)", validate_symbol)
        try:
            orders = self.order_manager.get_open_orders(symbol)
            if not orders:
                print(Fore.YELLOW + "No open orders found.")
                return

            table_data = []
            for o in orders:
                table_data.append([
                    o['orderId'], o['type'], o['side'], o['price'], o['origQty'], o['status']
                ])
            
            print(tabulate(table_data, headers=["ID", "Type", "Side", "Price", "Qty", "Status"], tablefmt="grid"))
            
            if self.confirm_action("Cancel an order?"):
                order_id = self.get_user_input("Enter Order ID to cancel")
                self.order_manager.cancel_order(symbol, order_id)
                print(Fore.GREEN + "Order Cancelled!")

        except Exception as e:
            print(Fore.RED + f"Error: {e}")

    def strategies_menu(self):
        print(Fore.CYAN + "\n--- Advanced Strategies ---")
        print("1. TWAP (Time-Weighted Average Price)")
        print("0. Back")
        
        choice = input("Select strategy: ")
        
        if choice == '1':
            try:
                symbol = self.get_user_input("Symbol", validate_symbol)
                side = self.get_user_input("Side", validate_side)
                total_qty = self.get_user_input("Total Quantity", validate_quantity, float)
                duration = self.get_user_input("Duration (minutes)", type_func=int)
                num_orders = self.get_user_input("Number of Orders", type_func=int)

                if self.confirm_action(f"Start TWAP: {side} {total_qty} {symbol} over {duration}m?"):
                    self.strategy_manager.execute_twap(symbol, side, total_qty, duration, num_orders)
                    print(Fore.GREEN + "Strategy Completed!")
            except Exception as e:
                print(Fore.RED + f"Strategy Error: {e}")

    def confirm_action(self, message):
        response = input(Fore.YELLOW + f"{message} (y/n): " + Style.RESET_ALL).lower()
        return response == 'y'

    def run(self):
        self.print_header()
        while True:
            print(Fore.CYAN + "\n--- Main Menu ---")
            print("1. View Balance")
            print("2. Place Order")
            print("3. Manage Open Orders")
            print("4. Advanced Strategies")
            print("0. Exit")
            
            choice = input("Select option: ")
            
            if choice == '1':
                self.view_balance()
            elif choice == '2':
                self.place_order_menu()
            elif choice == '3':
                self.view_open_orders()
            elif choice == '4':
                self.strategies_menu()
            elif choice == '0':
                print(Fore.GREEN + "Goodbye!")
                break
            else:
                print(Fore.RED + "Invalid option.")

if __name__ == "__main__":
    cli = TradingCLI()
    cli.run()
