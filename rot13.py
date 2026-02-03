from cesar import cesar_cifrar

def rot13(mensaje):
    return cesar_cifrar(mensaje, 13)

if __name__ == "__main__":
    msg = "Hola Mundo"
    cifrado = rot13(msg)
    descifrado = rot13(cifrado)
    print(f"Original: {msg}")
    print(f"ROT13: {cifrado}")
    print(f"Descifrado ROT13: {descifrado}")
