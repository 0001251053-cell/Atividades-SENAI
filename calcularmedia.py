
def avaliar_media(nome, nota1, nota2, nota3, nota4):
    media = (nota1 + nota2 + nota3 + nota4) / 4

    if media >= 6:
        return nome + " - Aprovado"
    elif media >= 4:
        return nome + " - Recuperação"
    else:
        return nome + " - Reprovado"



nome = input("Digite o nome do aluno: ")

nota1 = float(input("Digite a primeira nota: "))
nota2 = float(input("Digite a segunda nota: "))
nota3 = float(input("Digite a terceira nota: "))
nota4 = float(input("Digite a quarta nota: "))

resultado = avaliar_media(nome, nota1, nota2, nota3, nota4)

print(resultado)