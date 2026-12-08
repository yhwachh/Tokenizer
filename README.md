# Tokenizer — 42 Academy Token

## 1. Présentation du projet

Le projet **Tokenizer** consiste à créer et déployer un jeton numérique (token) sur une blockchain publique.

L'objectif est de développer un contrat intelligent en Solidity respectant le standard ERC-20, compatible avec le standard BEP-20 de la BNB Smart Chain.

Le jeton créé dans le cadre de ce projet s'appelle **42 Academy Token** et possède le symbole **42AT**.

## 2. Informations sur le token

| Propriété | Valeur |
|---|---|
| Nom | 42 Academy Token |
| Symbole | 42AT |
| Standard | ERC-20 compatible BEP-20 |
| Blockchain | BNB Smart Chain Testnet |
| Identifiant du réseau | 97 |
| Décimales | 18 |
| Quantité initiale | 1 000 000 42AT |

La totalité des tokens est créée lors du déploiement du contrat et attribuée au portefeuille de son créateur.

## 3. Contrat intelligent

Le contrat intelligent est développé en Solidity et utilise l'implémentation ERC-20 fournie par la bibliothèque OpenZeppelin.

Il propose les fonctionnalités standards suivantes :

- `totalSupply()` : retourne la quantité totale de tokens existants.
- `balanceOf()` : retourne le solde d'une adresse.
- `transfer()` : permet de transférer des tokens.
- `approve()` : autorise une autre adresse à dépenser des tokens.
- `transferFrom()` : permet un transfert à partir d'une autorisation préalable.

Lors du déploiement, 1 000 000 tokens sont créés et attribués à l'adresse du portefeuille déployeur.

## 4. Déploiement sur la blockchain

Le contrat a été déployé sur le réseau de test BNB Smart Chain Testnet.

**Adresse du contrat :**

`0x16a0f693b377F72d0f5Adca4F6190033B252f50a`

**Identifiant de la transaction :**

`9a8c4985c7997df4aa12cfc3894ca34341f7960fa1eb743849c6cb14e8af0e31`

**Explorateur de blockchain :**

[Consulter le contrat sur BscScan Testnet](https://testnet.bscscan.com/address/0x16a0f693b377F72d0f5Adca4F6190033B252f50a)

## 5. Organisation du projet

```text
Tokenizer/
├── README.md
├── .gitignore
├── code/
│   ├── contracts/
│   │   └── Token42.sol
│   ├── scripts/
│   │   ├── compile.py
│   │   └── deploy.py
│   └── openzeppelin-contracts/
├── deployment/
│   ├── compiled_token.json
│   └── deployment_info.json
└── documentation/
```

Le fichier `.env` et l'environnement virtuel Python sont volontairement exclus du dépôt Git afin de protéger les informations sensibles et d'éviter de publier des fichiers inutiles.

## 6. Technologies utilisées

- **Solidity 0.8.24** : développement du contrat intelligent.
- **OpenZeppelin Contracts 5.2.0** : bibliothèque utilisée pour l'implémentation ERC-20.
- **Python 3.11** : automatisation de la compilation et du déploiement.
- **Web3.py** : communication avec la blockchain.
- **py-solc-x** : intégration du compilateur Solidity.
- **BNB Smart Chain Testnet** : réseau utilisé pour le déploiement.
- **MetaMask** : gestion du portefeuille numérique.

## 7. Compilation du contrat

Activer l'environnement virtuel Python :

```bash
source .venv/bin/activate
```

Lancer la compilation :

```bash
python code/scripts/compile.py
```

Le fichier contenant l'ABI et le bytecode compilé est généré dans :

```text
deployment/compiled_token.json
```

## 8. Déploiement du contrat

Les variables d'environnement suivantes doivent être configurées dans un fichier `.env` local :

```env
BSC_TESTNET_RPC_URL=URL_DU_RPC_BSC_TESTNET
PRIVATE_KEY=VOTRE_CLE_PRIVEE
```

La clé privée ne doit jamais être publiée ou partagée.

Lancer le script de déploiement :

```bash
python code/scripts/deploy.py
```

Le script vérifie le réseau, charge le contrat compilé, prépare et signe la transaction, puis attend sa confirmation sur la blockchain.

## 9. Vérifications effectuées

Après le déploiement, plusieurs informations ont été vérifiées directement en interrogeant le contrat sur la blockchain.

Résultats obtenus :

- Nom du token : `42 Academy Token`
- Symbole : `42AT`
- Nombre de décimales : `18`
- Quantité totale : `1 000 000`
- Solde du portefeuille déployeur : `1 000 000`

Les résultats correspondent aux paramètres définis dans le contrat intelligent.

## 10. Réseau utilisé

Le projet utilise actuellement la **BNB Smart Chain Testnet**, un réseau destiné aux tests et au développement.

Les tokens créés sur ce réseau de test n'ont pas de valeur monétaire réelle.

## 11. Sécurité

Plusieurs précautions ont été prises :

- La clé privée est stockée localement dans le fichier `.env`.
- Le fichier `.env` est exclu du suivi Git grâce au `.gitignore`.
- Le contrat utilise la bibliothèque OpenZeppelin pour son implémentation ERC-20.
- Le script de déploiement vérifie l'identifiant du réseau avant l'envoi de la transaction.

## 12. Auteur

Projet réalisé dans le cadre du cursus de l'école 42.

---

**Tokenizer — 42 Academy Token (42AT)**