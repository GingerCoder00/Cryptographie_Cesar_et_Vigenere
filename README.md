# Chiffrement de César et Vigenère — Chiffrement et déchiffrement par décalage alphabétique

Une implémentation en Python des **chiffrements de César et Vigenère**, deux algorithmes classiques de chiffrement par substitution, permettant de chiffrer et déchiffrer des messages texte via un décalage sur l'alphabet.

---

## Description

Ce programme implémente :

- **Le chiffre de César** : Chaque lettre d'un message est remplacée par la lettre située `n` positions plus loin dans l'alphabet (modulo 26).
- **Le chiffre de Vigenère** : Chaque lettre est décalée selon une clé textuelle, offrant une sécurité accrue par rapport à César.

Les deux méthodes incluent une étape de **nettoyage du message** pour garantir un traitement uniforme : passage en majuscules, suppression des espaces et des caractères spéciaux.

---

## 🗂️ Structure du projet

```
cryptographie/
├── cesar.py         # Script pour le chiffrement de César
├── vigenere.py      # Script pour le chiffrement de Vigenère
├── LICENSE          # LICENSE du projet
└── README.md        # Ce fichier
```

---

## Prérequis

- Python 3.7 ou supérieur
- Aucune dépendance externe

---

## Utilisation

### Chiffrement de César

#### Chiffrer un message

```python
from cesar import nettoyage, decalage

message = "Bonjour le monde !"
offset = 3

message_propre = nettoyage(message)       # → "BONJOURLEMONDE"
message_chiffre = decalage(message_propre, offset)  # → "ERQMRXUOHPRQGH"

print(message_chiffre)
```

#### Déchiffrer un message

```python
from cesar import recalage

code = "ERQMRXUOHPRQGH"
onset = 3

message_dechiffre = recalage(code, onset)  # → "BONJOURLEMONDE"

print(message_dechiffre)
```

---

### Chiffrement de Vigenère

#### Chiffrer un message

```python
from vigenere import nettoyage, chiffrement

message = "Bonjour le monde !"
cle = "CLE"

message_propre = nettoyage(message)       # → "BONJOURLEMONDE"
message_chiffre = chiffrement(message_propre, cle)  # → "CSOPKQWZQVQF..."

print(message_chiffre)
```

#### Déchiffrer un message

```python
from vigenere import dechiffrement

code = "CSOPKQWZQVQF..."
cle = "CLE"

message_dechiffre = dechiffrement(code, cle)  # → "BONJOURLEMONDE"

print(message_dechiffre)
```

---

## Fonctionnement détaillé

### Principe mathématique

#### César

- **Chiffrement** : `C = (L - 65 + offset) mod 26 + 65`
- **Déchiffrement** : `M = (C - 65 - onset) mod 26 + 65`

#### Vigenère

- **Chiffrement** : `C = (L + K) mod 26` où `K` est la valeur ASCII de la lettre de la clé (modulo 26).
- **Déchiffrement** : `M = (C - K) mod 26`

---

### Fonctions


| Méthode      | Fonction                   | Paramètres                  | Rôle                                                                         |
| ------------ | -------------------------- | --------------------------- | ---------------------------------------------------------------------------- |
| **César**    | `nettoyage(msg)`           | `msg : str`                 | Prépare le message : majuscules, suppression espaces et caractères spéciaux. |
| &nbsp;       | `decalage(msg, offset)`    | `msg : str`, `offset : int` | Chiffre le message avec un décalage de `offset` positions.                   |
| &nbsp;       | `recalage(code, onset)`    | `code : str`, `onset : int` | Déchiffre le code en reculant de `onset` positions.                          |
| **Vigenère** | `chiffrement(msg, cle)`    | `msg : str`, `cle : str`    | Chiffre le message avec la clé `cle`.                                        |
| &nbsp;       | `dechiffrement(code, cle)` | `code : str`, `cle : str`   | Déchiffre le code avec la clé `cle`.                                         |


---

### Caractères spéciaux supprimés par `nettoyage`

```
& # ' { } ( ) @ [ ] - _ | ` °
```

---

## Exemple complet

### César

```python
message = "Vive la NSI !"
offset = 13  # ROT13

propre = nettoyage(message)        # → "VIVENSI"
chiffre = decalage(propre, offset)  # → "IVIVAFH"
retour = recalage(chiffre, offset)  # → "VIVENSI"

print(f"Original  : {propre}")
print(f"Chiffré   : {chiffre}")
print(f"Déchiffré : {retour}")
```

### Vigenère

```python
message = "Vive la NSI !"
cle = "CLEF"

propre = nettoyage(message)               # → "VIVENSI"
chiffre = chiffrement(propre, cle)       # → "VQJE..."
retour = dechiffrement(chiffre, cle)     # → "VIVENSI"

print(f"Original  : {propre}")
print(f"Chiffré   : {chiffre}")
print(f"Déchiffré : {retour}")
```

---

## Limitations

- Seules les **lettres de l'alphabet latin** (A–Z) sont chiffrées.
- Les chiffres et les caractères accentués (`é`, `à`, `ç`…) ne sont pas gérés.
- Le chiffre de César est **très faible cryptographiquement** (25 décalages possibles).
- L'espace et la ponctuation sont supprimés, ce qui peut rendre le déchiffrement ambigu sans contexte.

---

## Pistes d'amélioration

- Gérer les **caractères accentués** français (`é`, `è`, `ê`, `à`, `ç`…).
- Préserver les **espaces et la ponctuation** dans le message chiffré.
- Implémenter une **attaque par force brute** pour le chiffrement de César.
- Implémenter une **analyse de fréquences** pour retrouver la clé sans la connaître.
- Ajouter une interface utilisateur graphique (GUI).

---

## Auteur

Créé par **LE GULUDEC ARTHUR** — Décembre 2025

---

## Licence

Ce projet est distribué sous licence **MIT**. Voir le fichier [LICENSE](LICENSE) pour plus de détails.
