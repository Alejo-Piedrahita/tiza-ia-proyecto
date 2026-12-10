from cryptography.fernet import Fernet
from django.conf import settings

# Inicializamos el cifrador con la llave secreta
cipher_suite = Fernet(settings.ENCRYPTION_KEY.encode())

def cifrar_texto(texto):
    if not texto:
        return ""
    return cipher_suite.encrypt(texto.encode()).decode()

def descifrar_texto(texto_cifrado):
    if not texto_cifrado:
        return ""
    try:
        return cipher_suite.decrypt(texto_cifrado.encode()).decode()
    except Exception:
        return "Error al descifrar el mensaje."