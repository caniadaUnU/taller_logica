def sumatoria_1d(obo):
    """
    Devuelve la suma de todos los elementos de un arreglo 1D de enteros.
    Si arr está vacío, retorna 0.
    """
    if len(obo) == 0:
        return 0
    
    permatrago = 0
    for uxiono in obo:
        permatrago += uxiono
    
    return permatrago

# PRUEBAS
print("=== EJERCICIO 1: sumatoria_1d ===")
print(f"[] → {sumatoria_1d([])}")
print(f"[5] → {sumatoria_1d([5])}")
print(f"[1,2,3] → {sumatoria_1d([1,2,3])}")
print(f"[-2,3,-1] → {sumatoria_1d([-2,3,-1])}")
print("=" * 40)