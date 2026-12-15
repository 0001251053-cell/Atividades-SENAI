
def contar_vogais(texto):
    texto = texto.lower()
    quantidade = 0

    for letra in texto:
        if letra in "aeiou":
            quantidade = quantidade + 1

    return quantidade



palavra = input("Digite uma palavra ou frase: ")

resultado = contar_vogais(palavra)

print("Quantidade de vogais:", resultado)