def insercion(uxiono):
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

def buscar_binaria(arreglo_ordenado, elemento_deseado):
    izquierda = 0
    derecha = len(arreglo_ordenado) - 1
    
    while izquierda <= derecha:
        medio = (izquierda + derecha) // 2
        
        if arreglo_ordenado[medio] == elemento_deseado:
            return medio
        elif arreglo_ordenado[medio] < elemento_deseado:
            izquierda = medio + 1
        else:
            derecha = medio - 1
    
    return -1

def ordenar_y_buscar(arreglo_original, objetivo_principal):
    copia_ordenada = insercion(arreglo_original)
    indice_encontrado = buscar_binaria(copia_ordenada, objetivo_principal)
    
    return (copia_ordenada, indice_encontrado)

# PRUEBAS
print("=== EJERCICIO 12: ordenar_y_buscar ===")
print(f"([12,5,7,5,9,1], 7) → {ordenar_y_buscar([12,5,7,5,9,1], 7)}")
print(f"([12,5,7,5,9,1], 20) → {ordenar_y_buscar([12,5,7,5,9,1], 20)}")
print(f"([], 5) → {ordenar_y_buscar([], 5)}")
print(f"([3], 3) → {ordenar_y_buscar([3], 3)}")
print("=" * 40)

#yo se que me complice la vida con ese codigo todo largo pero fue la manera en la que me sirvio(si me vi como 7 tutoriales en youtube y le pregunta a la ia como monda hacia esta verga y nada me sirvio mas que hacerlo por mi cuenta
# )