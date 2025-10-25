def burbuja(padalustro):
    """
    Devuelve una NUEVA lista ordenada ascendentemente usando Burbuja.
    """
    if len(padalustro) <= 1:
        return padalustro.copy()
    
    lista_ordenada = padalustro.copy()
    n = len(lista_ordenada)
    
    for i in range(n):
        for j in range(0, n - i - 1):
            if lista_ordenada[j] > lista_ordenada[j + 1]:
                lista_ordenada[j], lista_ordenada[j + 1] = lista_ordenada[j + 1], lista_ordenada[j]
    
    return lista_ordenada

# PRUEBAS
print("=== EJERCICIO 6: burbuja ===")
print(f"[3,1,2] → {burbuja([3,1,2])}")
print(f"[5,2,8,1,9] → {burbuja([5,2,8,1,9])}")
print(f"[] → {burbuja([])}")
print(f"[1] → {burbuja([1])}")
print("=" * 40)