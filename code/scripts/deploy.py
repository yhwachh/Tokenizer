import json
import os
from pathlib import Path
from dotenv import load_dotenv
from web3 import Web3

# Chemins du projet
ROOT = Path(__file__).resolve().parents[2]
load_dotenv(ROOT / ".env")

RPC_URL = os.getenv("BSC_TESTNET_RPC_URL")
PRIVATE_KEY = os.getenv("PRIVATE_KEY")

if not RPC_URL or not PRIVATE_KEY:
    raise SystemExit("Erreur : RPC_URL ou PRIVATE_KEY manquant dans .env")

# Connexion à BNB Smart Chain Testnet
w3 = Web3(Web3.HTTPProvider(RPC_URL))

if not w3.is_connected():
    raise SystemExit("Erreur : impossible de joindre BNB Testnet")

if w3.eth.chain_id != 97:
    raise SystemExit("Erreur : le réseau n'est pas BNB Testnet (chain ID 97)")

# Chargement du contrat compilé
artifact_path = ROOT / "deployment" / "compiled_token.json"

with open(artifact_path, "r") as file:
    artifact = json.load(file)

abi = artifact["abi"]
bytecode = artifact["evm"]["bytecode"]["object"]

if not bytecode:
    raise SystemExit("Erreur : bytecode vide")

if not bytecode.startswith("0x"):
    bytecode = "0x" + bytecode

# Vérification du portefeuille
account = w3.eth.account.from_key(PRIVATE_KEY)
address = account.address
balance = w3.eth.get_balance(address)
balance_bnb = w3.from_wei(balance, "ether")

print("Réseau : BNB Smart Chain Testnet")
print("Chain ID :", w3.eth.chain_id)
print("Adresse du portefeuille :", address)
print("Solde :", balance_bnb, "tBNB")

if balance == 0:
    raise SystemExit("Erreur : solde insuffisant")

# Préparation du contrat
contract = w3.eth.contract(abi=abi, bytecode=bytecode)
nonce = w3.eth.get_transaction_count(address)

gas_estimate = contract.constructor().estimate_gas({
    "from": address
})

gas_price = w3.eth.gas_price
gas_limit = int(gas_estimate * 1.20)

transaction = contract.constructor().build_transaction({
    "from": address,
    "nonce": nonce,
    "chainId": 97,
    "gas": gas_limit,
    "gasPrice": gas_price,
})

estimated_cost = w3.from_wei(gas_limit * gas_price, "ether")

print("Estimation des frais :", estimated_cost, "tBNB")
print("\nLe contrat 42 Academy Token (42AT) va être déployé.")

confirmation = input("Pour confirmer, tape exactement DEPLOY : ")

if confirmation != "DEPLOY":
    raise SystemExit("Déploiement annulé. Aucun jeton envoyé.")

# Signature locale et envoi de la transaction
signed_tx = w3.eth.account.sign_transaction(transaction, PRIVATE_KEY)
tx_hash = w3.eth.send_raw_transaction(signed_tx.raw_transaction)

print("Transaction envoyée :", tx_hash.hex())
print("Attente de la confirmation...")

receipt = w3.eth.wait_for_transaction_receipt(tx_hash, timeout=180)

if receipt.status != 1:
    raise SystemExit("Échec du déploiement. Consulte la transaction sur BscScan.")

# Sauvegarde des informations du contrat
deployment_info = {
    "network": "BNB Smart Chain Testnet",
    "chain_id": 97,
    "token_name": "42 Academy Token",
    "token_symbol": "42AT",
    "deployer": address,
    "contract_address": receipt.contractAddress,
    "transaction_hash": tx_hash.hex(),
    "block_number": receipt.blockNumber,
}

output_path = ROOT / "deployment" / "deployment_info.json"

with open(output_path, "w") as file:
    json.dump(deployment_info, file, indent=4)

print("\nDEPLOIEMENT REUSSI !")
print("Adresse du contrat :", receipt.contractAddress)
print("Transaction :", tx_hash.hex())
print("Informations sauvegardées dans :", output_path)
print("Explorateur : https://testnet.bscscan.com/address/" + receipt.contractAddress)
