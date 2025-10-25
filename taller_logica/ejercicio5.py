def eliminar_en_pos(permatrago, posicion_critica):
    """
    Regresa una NUEVA lista sin el elemento en pos.
    """
    if posicion_critica < 0 or posicion_critica >= len(permatrago):
        return None
    
    nueva_estructura = []
    for indice_actual, valor_cosmico in enumerate(permatrago):
        if indice_actual != posicion_critica:
            nueva_estructura.append(valor_cosmico)
    
    return nueva_estructura

# PRUEBAS
print("=== EJERCICIO 5: eliminar_en_pos ===")
print(f"([4,6,8,10,12], 2) → {eliminar_en_pos([4,6,8,10,12], 2)}")
print(f"([1,2,3], 0) → {eliminar_en_pos([1,2,3], 0)}")
print(f"([7,8,9], 2) → {eliminar_en_pos([7,8,9], 2)}")
print("=" * 40)