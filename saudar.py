
def saudar(nome, periodo="dia"):
    if periodo == "manhã":
        return "Bom dia, " + nome + "!"
    elif periodo == "tarde":
        return "Boa tarde, " + nome + "!"
    elif periodo == "noite":
        return "Boa noite, " + nome + "!"
    else:
        return "Bom dia, " + nome + "!"


while True:

    print("\n===== SAUDAÇÃO =====")

    nome = input("Digite seu nome: ")
    periodo = input("Digite o período (manhã, tarde ou noite): ")

    resultado = saudar(nome, periodo)

    print(resultado)

    break