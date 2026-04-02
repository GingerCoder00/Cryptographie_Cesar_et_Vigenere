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

def cryptage(msg:str, cle:str)->str:
    """Cette fonction prend en paramètre un message et une clé et retourne le message
    crypté grâce à la méthode Vigenere
    Précondition : Le message doit être nettoyé"""
    new_msg = ""
    extand_cle = ""
    i = 0
    while len(extand_cle) < len(msg):
        extand_cle += f"{cle[i]}"
        i += 1
        if i == len(cle):
            i = 0
    j = 0
    for lettre in msg:
        new_msg += f"{chr(65 + (ord(lettre) - 65 + (ord(extand_cle[j]) - 64)) % 26)}"
        j += 1
    return new_msg

def decryptage(code:str, cle:str)->str:
    """Cette fonction prend en paramètre un code et une clé et retourne le code
    decrypté grâce à la méthode Vigenere inversé
    Précondition : Le message doit être nettoyé"""
    new_code = ""
    extand_cle = ""
    i = 0
    while len(extand_cle) < len(code):
        extand_cle += f"{cle[i]}"
        i += 1
        if i == len(cle):
            i = 0
    j = 0
    for lettre in code:
        new_code += f"{chr(65 + (ord(lettre) - 65 - (ord(extand_cle[j]) - 64)) % 26)}"
        j += 1
    return new_code
