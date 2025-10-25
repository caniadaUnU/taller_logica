def buscar_binaria(arreglo_ordenado, elemento_deseado):
    """
    Retorna el índice del objetivo en un arreglo ORDENADO ascendente; -1 si no está.
    """
    izquierda = 0
    derecha = len(arreglo_ordenado) - 1
    
    while izquierda <= derecha:
        medio = (izquierda + derecha) // 2
        
        if arreglo_ordenado[medio] == elemento_deseado:
            return medio
        elif arreglo_ordenado[medio] < elemento_deseado:
            izquierda = medio + 1
        else:
            derecha = medio - 1
    
    return -1

# PRUEBAS
print("=== EJERCICIO 9: buscar_binaria ===")
print(f"([1,2,4,5,9], 5) → {buscar_binaria([1,2,4,5,9], 5)}")
print(f"([1,2,4,5,9], 6) → {buscar_binaria([1,2,4,5,9], 6)}")
print(f"([1,2,2,3,4], 2) → {buscar_binaria([1,2,2,3,4], 2)}")
print(f"([], 1) → {buscar_binaria([], 1)}")
print("=" * 40)