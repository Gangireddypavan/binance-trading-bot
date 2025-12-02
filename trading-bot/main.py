from ui.cli import TradingCLI

if __name__ == "__main__":
    try:
        app = TradingCLI()
        app.run()
    except KeyboardInterrupt:
        print("\nExiting...")
    except Exception as e:
        print(f"Fatal Error: {e}")
