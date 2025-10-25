def traspuesta(matriz_original):
    """
    Devuelve la TRASPUESTA de m. Soporta matrices rectangulares.
    """
    if len(matriz_original) == 0:
        return []
    
    filas_original = len(matriz_original)
    columnas_original = len(matriz_original[0])
    
    matriz_transpuesta = []
    for j in range(columnas_original):
        nueva_fila = []
        for i in range(filas_original):
            nueva_fila.append(matriz_original[i][j])
        matriz_transpuesta.append(nueva_fila)
    
    return matriz_transpuesta

# PRUEBAS
print("=== EJERCICIO 11: traspuesta ===")
print(f"[[1,2,3],[4,5,6]] → {traspuesta([[1,2,3],[4,5,6]])}")
print(f"[[1,4],[2,5],[3,6]] → {traspuesta([[1,4],[2,5],[3,6]])}")
print(f"[[]] → {traspuesta([[]])}")
print("=" * 40)
