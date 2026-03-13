"""Main entry point for Pumpline Rural Septic Network CLI."""
import argparse
from src.core.app import PumplineApp

def main() -> None:
    parser = argparse.ArgumentParser(description="Pumpline Rural Septic Network")
    parser.add_argument("--version", action="version", version="Pumpline MVP 0.1.0")
    parser.add_argument("--action", choices=["list", "add"], help="Action to perform", default="list")
    args = parser.parse_args()

    app = PumplineApp()
    if args.action == "list":
        print(f"Providers: {app.list_providers()}")
    elif args.action == "add":
        app.add_provider("Bob's Septic")
        print("Added provider.")

if __name__ == "__main__":
    main()
