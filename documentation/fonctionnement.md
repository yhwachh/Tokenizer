# Documentation technique — 42 Academy Token

## 1. Présentation du projet

**42 Academy Token (42AT)** est un token numérique créé dans le cadre du projet Tokenizer de l'école 42.

Le token est déployé sur la blockchain BNB Smart Chain Testnet. Il respecte le standard ERC-20, compatible avec l'interface BEP-20 utilisée sur BNB Smart Chain.

Ce projet permet de comprendre les principales étapes de création, de compilation et de déploiement d'un smart contract.

## 2. Caractéristiques du token

| Propriété | Valeur |
|---|---|
| Nom | 42 Academy Token |
| Symbole | 42AT |
| Standard | ERC-20 / compatible BEP-20 |
| Blockchain | BNB Smart Chain Testnet |
| Chain ID | 97 |
| Décimales | 18 |
| Offre initiale | 1 000 000 tokens |

Les tokens sont créés au moment du déploiement et attribués intégralement à l'adresse qui déploie le contrat.

**Attention :** il s'agit d'un déploiement sur un réseau de test. Les tokens n'ont pas de valeur monétaire réelle.

## 3. Fonctionnement du smart contract

Le smart contract est écrit en Solidity dans le fichier :

`code/contracts/Token42.sol`

Il utilise la bibliothèque OpenZeppelin et hérite du contrat `ERC20`.

Lors du déploiement, le constructeur initialise le nom et le symbole du token, puis crée une offre initiale d'un million de tokens.

La fonction `_mint` attribue cette quantité à l'adresse du déployeur.

### Fonctions principales

Le contrat utilise les fonctions standard ERC-20 :

- `name()` : retourne le nom du token.
- `symbol()` : retourne le symbole du token.
- `decimals()` : retourne le nombre de décimales.
- `totalSupply()` : retourne l'offre totale.
- `balanceOf(address)` : retourne le solde d'une adresse.
- `transfer(address, amount)` : permet de transférer des tokens.
- `approve(address, amount)` : autorise une autre adresse à dépenser une quantité de tokens.
- `transferFrom(address, address, amount)` : permet un transfert dans la limite d'une autorisation.

## 4. Compilation du contrat

La compilation est effectuée avec Python et la bibliothèque `py-solc-x`, qui permet d'utiliser le compilateur Solidity.

Le script utilisé est :

`code/scripts/compile.py`

Pour compiler le contrat, activer d'abord l'environnement virtuel à la racine du projet :

```bash
source .venv/bin/activate
```

Puis lancer :

```bash
python code/scripts/compile.py
```

En cas de réussite, le script génère le fichier :

`deployment/compiled_token.json`

Ce fichier contient notamment l'ABI et le bytecode nécessaires au déploiement et à l'interaction avec le contrat.

## 5. Déploiement sur BNB Smart Chain Testnet

Le déploiement est réalisé avec le script :

`code/scripts/deploy.py`

Le script utilise les informations de connexion définies dans le fichier `.env` :

- `BSC_TESTNET_RPC_URL` : adresse du serveur RPC du réseau de test.
- `PRIVATE_KEY` : clé privée du portefeuille utilisé pour le déploiement.

La clé privée doit rester secrète. Le fichier `.env` ne doit jamais être publié sur GitHub.

Pour lancer le déploiement :

```bash
python code/scripts/deploy.py
```

Le script vérifie le réseau et le portefeuille, estime les frais, puis demande une confirmation avant d'envoyer la transaction.

## 6. Informations du déploiement

Le contrat a été déployé sur BNB Smart Chain Testnet.

**Adresse du contrat :**

`0x16a0f693b377F72d0f5Adca4F6190033B252f50a`

**Identifiant de transaction :**

`9a8c4985c7997df4aa12cfc3894ca34341f7960fa1eb743849c6cb14e8af0e31`

**Explorateur blockchain :**

https://testnet.bscscan.com/address/0x16a0f693b377F72d0f5Adca4F6190033B252f50a

Les informations du déploiement sont également enregistrées dans :

`deployment/deployment_info.json`

## 7. Vérification du token

Après le déploiement, plusieurs informations ont été vérifiées en interrogeant le smart contract :

- Nom : 42 Academy Token
- Symbole : 42AT
- Décimales : 18
- Offre totale : 1 000 000 tokens
- Solde de l'adresse du déployeur : 1 000 000 tokens

Ces résultats confirment que le contrat a été déployé et que l'offre initiale a bien été attribuée au déployeur.

## 8. Sécurité

Quelques précautions sont importantes :

- La clé privée ne doit jamais être partagée.
- Le fichier `.env` est exclu du dépôt grâce au `.gitignore`.
- Le contrat utilise la bibliothèque OpenZeppelin pour s'appuyer sur une implémentation standard du token ERC-20.
- Le déploiement a été effectué sur un réseau de test et non sur le réseau principal.

## 9. Conclusion

Ce projet met en pratique les étapes essentielles de création d'un token sur une blockchain : écriture du smart contract, compilation, préparation du portefeuille, déploiement et vérification des informations sur un explorateur blockchain.

Il constitue une première expérience de développement et de déploiement d'un token compatible ERC-20 sur BNB Smart Chain.