import sys
import os

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from cesar import cesar_cifrar, cesar_descifrar
from rot13 import rot13
from vigenere import vigenere_cifrar, vigenere_descifrar
from frecuencias import analisis_frecuencia, imprimir_tabla

def probar_cesar():
    mensaje = "La criptografia es  chilera"
    desplazamiento = 5
    cifrado = cesar_cifrar(mensaje, desplazamiento)
    descifrado = cesar_descifrar(cifrado, desplazamiento)
    
    print(f"Mensaje original: {mensaje}")
    print(f"Desplazamiento: {desplazamiento}")
    print(f"Cifrado: {cifrado}")
    print(f"Descifrado: {descifrado}")
    assert mensaje == descifrado

def probar_rot13():
    print("\n--- PRUEBA CIFRADO ROT13 ---")
    mensaje = "Hola mundo oculto"
    cifrado = rot13(mensaje)
    descifrado = rot13(cifrado)
    
    print(f"Mensaje original: {mensaje}")
    print(f"Cifrado: {cifrado}")
    print(f"Descifrado: {descifrado}")
    assert mensaje == descifrado

def probar_vigenere():
    print("\n--- PRUEBA CIFRADO VIGENÈRE ---")
    mensaje = "Ataque al amanecer en el punto norte"
    clave = "SECRETO"
    cifrado = vigenere_cifrar(mensaje, clave)
    descifrado = vigenere_descifrar(cifrado, clave)
    
    print(f"Mensaje original: {mensaje}")
    print(f"Clave: {clave}")
    print(f"Cifrado: {cifrado}")
    print(f"Descifrado: {descifrado}")
    assert mensaje == descifrado

def probar_frecuencias():
    print("\n--- PRUEBA ANÁLISIS DE FRECUENCIAS ---")
    mensaje = "Erase una vez en un lugar de la Mancha de cuyo nombre no quiero acordarme"
    print(f"Analizando: {mensaje}")
    freqs, total = analisis_frecuencia(mensaje)
    imprimir_tabla(freqs, total)

if __name__ == "__main__":
    probar_cesar()
    probar_rot13()
    probar_vigenere()
    probar_frecuencias()
    print("\nTodas las pruebas se ejecutaron correctamente.")
