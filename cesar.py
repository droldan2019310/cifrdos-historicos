def cesar_cifrar(mensaje, desplazamiento):
    resultado = ""
    for char in mensaje:
        if char.isalpha():
            start = ord('A') if char.isupper() else ord('a')
            cifrado = (ord(char) - start + desplazamiento) % 26
            resultado += chr(start + cifrado)
        else:
            resultado += char
    return resultado

def cesar_descifrar(mensaje, desplazamiento):
    return cesar_cifrar(mensaje, -desplazamiento)

if __name__ == "__main__":
    msg = "Hola Mundo"
    shift = 3
    cipher = cesar_cifrar(msg, shift)
    print(f"Original: {msg}")
    print(f"Cifrado (+{shift}): {cipher}")
    print(f"Descifrado: {cesar_descifrar(cipher, shift)}")
