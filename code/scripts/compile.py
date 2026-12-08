

# ============================================================
# PROJET TOKENIZER - 42 ACADEMY TOKEN
# Fichier : code/scripts/compile.py
#
# OBJECTIF :
# Compiler notre smart contract Solidity Token42.sol
# et générer un fichier JSON contenant :
# - L'ABI du contrat
# - Le bytecode du contrat
#
# IMPORTANT :
# Ce script compile le contrat, mais ne le déploie pas
# encore sur la blockchain.
# ============================================================


# ------------------------------------------------------------
# 1. IMPORTER LES BIBLIOTHEQUES NECESSAIRES
# ------------------------------------------------------------

# json : permet de créer et d'écrire des fichiers JSON.
import json

# Path : permet de manipuler facilement les chemins
# des fichiers et des dossiers.
from pathlib import Path

# compile_standard : permet de compiler du code Solidity.
# set_solc_version : permet de choisir la version de Solidity.
from solcx import compile_standard, set_solc_version


# ------------------------------------------------------------
# 2. TROUVER LA RACINE DU PROJET
# ------------------------------------------------------------

# __file__ représente le chemin du fichier Python actuel.
# resolve() récupère son chemin absolu.
# parents[2] remonte de code/scripts jusqu'à Tokenizer.
#
# Cela permet de retrouver automatiquement la racine
# du projet, sans dépendre du terminal utilisé.

ROOT = Path(__file__).resolve().parents[2]


# ------------------------------------------------------------
# 3. DEFINIR LES CHEMINS DES FICHIERS
# ------------------------------------------------------------

# Chemin vers notre smart contract Solidity.
CONTRACT_FILE = ROOT / "code/contracts/Token42.sol"

# Chemin vers les contrats Solidity d'OpenZeppelin.
# Nous en avons besoin car notre token utilise ERC20.
OPENZEPPELIN_DIR = ROOT / "code/openzeppelin-contracts/contracts"


# ------------------------------------------------------------
# 4. LIRE NOTRE SMART CONTRACT TOKEN42
# ------------------------------------------------------------

# On ouvre le fichier Token42.sol en mode lecture ("r").
# encoding="utf-8" définit l'encodage du texte.
# read() récupère tout le contenu du fichier.
#
# Le code Solidity est maintenant stocké dans token_source.

with open(CONTRACT_FILE, "r", encoding="utf-8") as file:
    token_source = file.read()


# ------------------------------------------------------------
# 5. PREPARER LES SOURCES POUR LE COMPILATEUR SOLIDITY
# ------------------------------------------------------------

# Solidity a besoin de connaître les fichiers sources
# et leur contenu pour pouvoir compiler le contrat.
#
# On crée donc un dictionnaire Python appelé sources.
#
# "Token42.sol" est le nom du fichier.
# "content" contient le code Solidity lu précédemment.

sources = {
    "Token42.sol": {
        "content": token_source
    }
}


# ------------------------------------------------------------
# 6. CHARGER LES FICHIERS SOLIDITY D'OPENZEPPELIN
# ------------------------------------------------------------

# rglob("*.sol") recherche récursivement tous les fichiers
# qui possèdent l'extension .sol dans OpenZeppelin.
#
# Cela inclut les sous-dossiers.
#
# Nous devons charger ces fichiers car ERC20.sol utilise
# lui-même plusieurs autres contrats et interfaces.

for file_path in OPENZEPPELIN_DIR.rglob("*.sol"):

    # relative_to() retire le chemin du dossier OpenZeppelin.
    #
    # Exemple :
    # contracts/token/ERC20/ERC20.sol devient
    # token/ERC20/ERC20.sol

    relative_path = file_path.relative_to(OPENZEPPELIN_DIR)

    # as_posix() utilise des slashs "/" dans le chemin.
    #
    # On reconstruit le nom attendu par notre import Solidity :
    #
    # @openzeppelin/contracts/token/ERC20/ERC20.sol

    source_name = "@openzeppelin/contracts/" + relative_path.as_posix()

    # On ouvre le fichier Solidity trouvé en mode lecture.
    # On récupère son contenu et on l'ajoute au dictionnaire.
    #
    # Chaque fichier OpenZeppelin est donc disponible
    # pour le compilateur.

    with open(file_path, "r", encoding="utf-8") as file:
        sources[source_name] = {
            "content": file.read()
        }


# ------------------------------------------------------------
# 7. CHOISIR LA VERSION DU COMPILATEUR SOLIDITY
# ------------------------------------------------------------

# Notre contrat utilise :
# pragma solidity 0.8.24;
#
# Nous demandons donc à py-solc-x d'utiliser exactement
# la version 0.8.24 du compilateur Solidity.

set_solc_version("0.8.24")


# ------------------------------------------------------------
# 8. COMPILER NOTRE SMART CONTRACT
# ------------------------------------------------------------

# compile_standard() lance réellement la compilation.
#
# language :
# indique que notre code est écrit en Solidity.
#
# sources :
# contient notre contrat Token42 et les fichiers OpenZeppelin.
#
# outputSelection :
# indique les informations que nous voulons récupérer.
#
# abi :
# interface permettant à Python et aux applications
# de communiquer avec notre smart contract.
#
# evm.bytecode :
# code compilé destiné à être déployé sur la blockchain.
#
# solc_version :
# version du compilateur utilisée.

compiled = compile_standard(
    {
        "language": "Solidity",

        "sources": sources,

        "settings": {
            "outputSelection": {
                "Token42.sol": {
                    "Token42": ["abi", "evm.bytecode"]
                }
            }
        }
    },
    solc_version="0.8.24"
)


# ------------------------------------------------------------
# 9. RECUPERER LES INFORMATIONS DE NOTRE CONTRAT
# ------------------------------------------------------------

# Le compilateur retourne des informations sur les contrats.
#
# On récupère uniquement celles de notre contrat Token42.
#
# On obtient notamment :
# - abi : l'interface du contrat.
# - evm.bytecode : le code compilé.

contract = compiled["contracts"]["Token42.sol"]["Token42"]


# ------------------------------------------------------------
# 10. PREPARER LE DOSSIER DE SORTIE
# ------------------------------------------------------------

# On définit le dossier dans lequel enregistrer le résultat.
# Il s'agit du dossier deployment à la racine du projet.

output_dir = ROOT / "deployment"

# mkdir() crée le dossier s'il n'existe pas.
# exist_ok=True évite une erreur si le dossier existe déjà.

output_dir.mkdir(exist_ok=True)


# ------------------------------------------------------------
# 11. ENREGISTRER LE CONTRAT COMPILE DANS UN FICHIER JSON
# ------------------------------------------------------------

# On crée le fichier compiled_token.json.
#
# "w" signifie écriture (write).
#
# json.dump() transforme les données Python en JSON
# et les écrit dans le fichier.
#
# indent=4 rend le fichier plus facile à lire.

with open(output_dir / "compiled_token.json", "w", encoding="utf-8") as file:
    json.dump(contract, file, indent=4)


# ------------------------------------------------------------
# 12. AFFICHER LE RESULTAT DE LA COMPILATION
# ------------------------------------------------------------

# Ces messages permettent de confirmer que le script
# est arrivé jusqu'à la fin sans erreur.

print("Compilation réussie !")
print("Nom : 42 Academy Token")
print("Symbole : 42AT")
print("Fichier généré : deployment/compiled_token.json")


# ============================================================
# FIN DU SCRIPT DE COMPILATION
# ============================================================
