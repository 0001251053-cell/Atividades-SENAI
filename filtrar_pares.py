
def filtrar_pares(lista):
    pares = []

    for numero in lista:
        if numero % 2 == 0:
            pares.append(numero)

    return pares

numeros = [1, 4, 7, 10, 13, 16]

resultado = filtrar_pares(numeros)

print("Números pares:", resultado)