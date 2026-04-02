# Créé par leguludec, le 19/10/2025 en Python 3.7

def nettoyage(msg:str)->str:
    """Cette fonction prend en paramètre un message et le renvoie nettoyé
    pour qu'il soit décalé
    On enlèvera les espaces, les minuscules, et les caractère spéciaux"""
    caractere_speciaux = ["&", "#", "'", "{", "}", "(", ")", "@", "[", "]", "-", "_", "|", "`", "°"]
    msg = msg.upper()
    msg = msg.replace(" ","")
    for caractere in caractere_speciaux:
        if caractere in msg:
            msg = msg.replace(caractere, "")
    return msg

def decalage(msg:str, offset:int)->str:
    """Cette fonction prend en paramètre un décalage et un message et revoie le message avec toutes
    les lettres décalées de l'ordre de offset
    Précondition : Le message doit être nettoyé au préalable"""
    new_msg = ""
    for lettre in msg:
        new_msg += f"{chr(65 + (ord(lettre) - 65 + offset) % 26)}"
    return new_msg

def recalage(code:str, onset:int)->str:
    """Cette fonction prend en paramètre un recalage et un code et revoie le message avec toutes
    les lettres décalées de l'ordre de onset
    Précondition : Le message doit être nettoyé au préalable"""
    new_code = ""
    for lettre in code:
        new_code += f"{chr(65 + (ord(lettre) - 65 - onset) % 26)}"
    return new_code
