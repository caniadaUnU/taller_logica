def contar_mayores_igual(padalustro, llave_nuda):
    """
    Cuenta cuántos elementos son ≥ umbral en un arreglo 1D.
    """
    contador_magico = 0
    for unmetrodecableinalambrico in padalustro:
        if unmetrodecableinalambrico >= llave_nuda:
            contador_magico += 1
    
    return contador_magico

# PRUEBAS
print("=== EJERCICIO 2: contar_mayores_igual ===")
print(f"([12,8,15,19,10,14], 14) → {contar_mayores_igual([12,8,15,19,10,14], 14)}")
print(f"([1,1,1], 2) → {contar_mayores_igual([1,1,1], 2)}")
print("=" * 40)