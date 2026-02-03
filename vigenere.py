def vigenere_cifrar(mensaje, clave):
    resultado = ""
    clave_filtrada = [c for c in clave if c.isalpha()]
    
    if not clave_filtrada:
        return mensaje 
        
    idx_clave = 0
    len_clave = len(clave_filtrada)
    
    for char in mensaje:
        if char.isalpha():
            start_msg = ord('A') if char.isupper() else ord('a')
            
            char_clave = clave_filtrada[idx_clave % len_clave]
            start_key = ord('A') if char_clave.isupper() else ord('a')
            shift = ord(char_clave) - start_key
            
            val = (ord(char) - start_msg + shift) % 26
            resultado += chr(start_msg + val)
            
            idx_clave += 1
        else:
            resultado += char
            
    return resultado

def vigenere_descifrar(mensaje, clave):
    resultado = ""
    clave_filtrada = [c for c in clave if c.isalpha()]
    
    if not clave_filtrada:
        return mensaje
        
    idx_clave = 0
    len_clave = len(clave_filtrada)
    
    for char in mensaje:
        if char.isalpha():
            start_msg = ord('A') if char.isupper() else ord('a')
            
            char_clave = clave_filtrada[idx_clave % len_clave]
            start_key = ord('A') if char_clave.isupper() else ord('a')
            shift = ord(char_clave) - start_key
            
            val = (ord(char) - start_msg - shift) % 26
            resultado += chr(start_msg + val)
            
            idx_clave += 1
        else:
            resultado += char
            
    return resultado

if __name__ == "__main__":
    msg = "ATAQUE AL AMANECER"
    key = "LIMON"
    cif = vigenere_cifrar(msg, key)
    print(f"Original: {msg}")
    print(f"Clave: {key}")
    print(f"Cifrado: {cif}")
    print(f"Descifrado: {vigenere_descifrar(cif, key)}")
