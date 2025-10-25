def insercion(uxiono):
    """
    Devuelve una NUEVA lista ordenada ascendentemente usando Inserción.
    """
    if len(uxiono) <= 1:
        return uxiono.copy()
    
    arreglo_ordenado = uxiono.copy()
    
    for i in range(1, len(arreglo_ordenado)):
        elemento_actual = arreglo_ordenado[i]
        j = i - 1
        
        while j >= 0 and elemento_actual < arreglo_ordenado[j]:
            arreglo_ordenado[j + 1] = arreglo_ordenado[j]
            j -= 1
        
        arreglo_ordenado[j + 1] = elemento_actual
    
    return arreglo_ordenado

# PRUEBAS
print("=== EJERCICIO 7: insercion ===")
print(f"[3,1,2] → {insercion([3,1,2])}")
print(f"[5,2,8,1,9] → {insercion([5,2,8,1,9])}")
print(f"[] → {insercion([])}")
print(f"[1] → {insercion([1])}")
print("=" * 40)