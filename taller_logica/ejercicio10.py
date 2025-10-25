def suma_total_2d(matriz_bidimensional):
    """
    Devuelve la suma de todos los elementos de una matriz rectangular.
    """
    suma_total = 0
    for fila_actual in matriz_bidimensional:
        for elemento_actual in fila_actual:
            suma_total += elemento_actual
    
    return suma_total

# PRUEBAS
print("=== EJERCICIO 10: suma_total_2d ===")
matriz_2x3 = [[1,2,3], [4,5,6]]
matriz_3x3 = [[1,2,3], [4,5,6], [7,8,9]]
print(f"[[1,2,3],[4,5,6]] → {suma_total_2d(matriz_2x3)}")
print(f"3x3 → {suma_total_2d(matriz_3x3)}")
print(f"[[]] → {suma_total_2d([[]])}")
print("=" * 40)
