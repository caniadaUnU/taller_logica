def buscar_lineal(obo, objetivo_buscado):
    """
    Retorna el índice de la PRIMERA coincidencia de objetivo o -1 si no está.
    """
    for indice_actual, valor_actual in enumerate(obo):
        if valor_actual == objetivo_buscado:
            return indice_actual
    
    return -1

# PRUEBAS
print("=== EJERCICIO 8: buscar_lineal ===")
print(f"([7,2,9,4,2], 2) → {buscar_lineal([7,2,9,4,2], 2)}")
print(f"([7,2,9,4,2], 5) → {buscar_lineal([7,2,9,4,2], 5)}")
print(f"([], 1) → {buscar_lineal([], 1)}")
print(f"([5], 5) → {buscar_lineal([5], 5)}")
print("=" * 40)