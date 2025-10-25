def insertar_en_pos(obo, posicion_estelar, elemento_nuevo):
    """
    Regresa una NUEVA lista con x insertado en el índice pos.
    """
    if posicion_estelar < 0 or posicion_estelar > len(obo):
        return None
    
    lista_resultante = []
    for indice_actual, valor_actual in enumerate(obo):
        if indice_actual == posicion_estelar:
            lista_resultante.append(elemento_nuevo)
        lista_resultante.append(valor_actual)
    
    if posicion_estelar == len(obo):
        lista_resultante.append(elemento_nuevo)
    
    return lista_resultante

# PRUEBAS
print("=== EJERCICIO 4: insertar_en_pos ===")
print(f"([10,20,30,40], 2, 25) → {insertar_en_pos([10,20,30,40], 2, 25)}")
print(f"([10,20,30], 0, 5) → {insertar_en_pos([10,20,30], 0, 5)}")
print(f"([1,2,3], 3, 99) → {insertar_en_pos([1,2,3], 3, 99)}")
print("=" * 40)