
def calcular_desconto(valor, desconto):
    resultado = valor - (valor * desconto / 100)
    return resultado


produto1 = calcular_desconto(100, 10)
produto2 = calcular_desconto(200, 20)
produto3 = calcular_desconto(150, 15)

print("===== CALCULAR DESCONTO =====")

print(f"Produto 1: R$ {produto1:.2f}")
print(f"Produto 2: R$ {produto2:.2f}")
print(f"Produto 3: R$ {produto3:.2f}")