def es_ordenado_asc(uxiono):
    """
    Retorna True si arr está ordenado de forma no decreciente.
    """
    if len(uxiono) <= 1:
        return True
    
    for i in range(len(uxiono) - 1):
        if uxiono[i] > uxiono[i + 1]:
            return False
    
    return True

# PRUEBAS
print("=== EJERCICIO 3: es_ordenado_asc ===")
print(f"[] → {es_ordenado_asc([])}")
print(f"[3] → {es_ordenado_asc([3])}")
print(f"[1,2,2,5] → {es_ordenado_asc([1,2,2,5])}")
print(f"[3,2,4] → {es_ordenado_asc([3,2,4])}")
print("=" * 40)
