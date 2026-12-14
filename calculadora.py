def somar(a,b):
    return a+b

def subtrair(a,b):
    return a-b

def multiplicar(a,b):
    return a*b

def dividir(a,b):
    if b == 0:
        return "Erro!"
    return a/b

while True:
    op = input("operação (+-*/0)!")

    if op == "0":
        break
    a = float(input("num 1:"))
    b = float(input("num 2:"))
    if op == "+":
        resultado = somar(a,b)
    elif op == "-":
        resultado = subtrair(a,b)
    elif op == "*":
        resultado = multiplicar(a,b)
    elif op == "/":
        resultado = dividir(a,b)
    else:
        print("Operação inválida!")
        continue
    print("Resultado:", resultado)