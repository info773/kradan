import sys

import pyfiglet
import requests
from bitcoinlib.encoding import EncodingError
from bitcoinlib.keys import Address
from rich.console import Console

BASE_URL = "https://mempool.space/api/address"

console = Console()


def banner():
    version = "v.0.2.0"
    logo = pyfiglet.figlet_format("KRADAN", font="doom") 

    console.print(logo, style="bold cyan")

    console.print(
        "[bold cyan]KR[/]ypto "
        "[bold cyan]AD[/]dress "
        "[bold cyan]AN[/]alyzer"
    )

    console.print(version, style="dim")
    console.print()


def is_valid_bitcoin_address(address):
    try:
        Address.parse(address)
        return True
    except EncodingError:
        return False

def fetch_address_data(address):
    url = f"{BASE_URL}/{address}"
    response = requests.get(url, timeout=30)
    response.raise_for_status()
    return response.json()


def fetch_transactions(address):
    url = f"{BASE_URL}/{address}/txs"
    response = requests.get(url, timeout=30)
    response.raise_for_status()
    return response.json()


def fetch_utxos(address):
    url = f"{BASE_URL}/{address}/utxo"
    response = requests.get(url, timeout=30)
    response.raise_for_status()
    return response.json()

# Example bitcoin address
# 1BoatSLRHtKNngkdXEeobR76b53LETtpyT

def main():
    banner()
    
    user_input_address = input("Address:\n> ")

    if not is_valid_bitcoin_address(user_input_address):
        print("Invalid Bitcoin address")
        sys.exit()

    address = fetch_address_data(user_input_address)
    
    print(address)




if __name__ == "__main__":
    main()