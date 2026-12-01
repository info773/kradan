# Example bitcoin address
# 1BoatSLRHtKNngkdXEeobR76b53LETtpyT

import sys

import pyfiglet
import requests
from bitcoinlib.encoding import EncodingError
from bitcoinlib.keys import Address
from rich.console import Console
from rich.table import Table

# from pprint import pprint

BASE_URL = "https://mempool.space/api/address"

console = Console()


def banner():
    version = "v.0.3.1"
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


def display_overview(address):
    data = fetch_address_data(address)
    stats = data["chain_stats"]
    
    received_count = stats["funded_txo_count"]
    received_amount = stats["funded_txo_sum"] / 100_000_000
    
    sent_count = stats["spent_txo_count"]
    sent_amount = stats["spent_txo_sum"] / 100_000_000
    
    transaction_count_total = stats["tx_count"]
    
    balance = received_amount - sent_amount
    utxo_count = received_count - sent_count
    
    table = Table(title="Address Overview")

    table.add_column("Statistic", style="cyan")
    table.add_column("Value", justify="right")

    table.add_row("Received Outputs", str(received_count))
    table.add_row("Spent Outputs", str(sent_count))
    table.add_row("Total Transactions", str(transaction_count_total))

    table.add_section()

    table.add_row("Received Amount", f"{received_amount:.8f} BTC")
    table.add_row("Spent Amount", f"{sent_amount:.8f} BTC")
    table.add_row("Current Balance", f"{balance:.8f} BTC", style="bold green")

    table.add_section()

    table.add_row("Unspent Outputs", str(utxo_count))

    console.print(table)
    
def display_transactions(address):
    # data (list)
    #   Transaction 0 (dict)
    #       txid
    #       version - (Transaction format version)
    #       locktime - (earliest permitted block hieght or time, when applicable)  
    #       vin (list of inputs)
    #       vout (list of outputs)
    #       size - (Transactin size un bytes)
    #       weight - (Transaction weight in units)
    #       fee - (fee in satoshi)
    #       status (dict) - (Blockchain confirmation information)
    data = fetch_transactions(address)
    
    for idx, tx in enumerate(data, start = 1):
        txid = tx["txid"]
        input_count = len(tx["vin"])
        output_count = len(tx["vout"])
        
        print(f"{idx}. TXID: {txid[:5]}...{txid[-5:]} | Inputs: {input_count} | Outputs: {output_count}")
    
    

def exit_program(address):
    print("KRADAN closed.")
    sys.exit(0)

# 1BoatSLRHtKNngkdXEeobR76b53LETtpyT

CHOICES = {
    "Overview": display_overview,
    "Transactions": display_transactions,
    "Exit": exit_program
}

def main():
    banner()

    address = input("Address:\n> ")

    if not is_valid_bitcoin_address(address):
        print("Invalid Bitcoin address")
        sys.exit(1)

    while True:
        print("\nChoose what information to display:\n")

        for idx, choice in enumerate(CHOICES, start=1):
            print(f"{idx}. {choice}")

        try:
            user_choice = int(input("> "))
        except ValueError:
            print("Invalid choice - please type a number")
            continue

        if not 1 <= user_choice <= len(CHOICES):
            print("Invalid choice - please choose an available option")
            continue

        selected = list(CHOICES.keys())[user_choice - 1]
        CHOICES[selected](address)
    
    




if __name__ == "__main__":
    main()