# Interface
print("= " * 35)
print("=== Calculadora de Desconto ===")
print("= " * 35)

# De o desconto com base no valor da compra
valor_compra = float(input("Valor da compra: "))

# desconto
desconto = 0
print("= " * 30)
if valor_compra < 50:
   desconto = 0
elif valor_compra < 100:
    desconto = 0.05
elif valor_compra < 200:
    desconto = 0.10
else:
    desconto = 0.15

# Cálculo
valor_final = valor_compra * (1 - desconto)

# Exibir resultado
print("\n" + "=" * 35)
print(f"Desconto aplicado: {desconto*100:.0f}%")
print(f"Valor final: R$ {valor_final:.2f}")
print("=" * 35)