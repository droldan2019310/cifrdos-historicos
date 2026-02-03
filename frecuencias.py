def analisis_frecuencia(mensaje):
   
    frecuencias = {}
    total = 0
    
    for char in mensaje:
        if char.isalpha():
            c = char.upper()
            frecuencias[c] = frecuencias.get(c, 0) + 1
            total += 1
            
    resultado_ordenado = dict(sorted(frecuencias.items(), key=lambda item: item[1], reverse=True))
    
    return resultado_ordenado, total

def imprimir_tabla(frecuencias, total):
    print(f"{'LETRA':<10} | {'FRECUENCIA':<12} | {'PORCENTAJE':<10}")
    print("-" * 40)
    for letra, count in frecuencias.items():
        porcentaje = (count / total) * 100 if total > 0 else 0
        print(f"{letra:<10} | {count:<12} | {porcentaje:.2f}%")

if __name__ == "__main__":
    texto = "Este es un mensaje de prueba para el analisis de frecuencias."
    freqs, tot = analisis_frecuencia(texto)
    print(f"Texto: {texto}\n")
    imprimir_tabla(freqs, tot)
