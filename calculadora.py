import sys

# Calculadora

print("=== Calculadora ===")
print("1 - Somar | 2 - Subtrair | 3 - Multiplicar | 4 - Dividir")

opção = input("Digite a opção desejada: [1, 2, 3, 4]")

if opção not in ["1", "2", "3", "4"]:
    print("Opção inválida")
    sys.exit()

# Se a opção for válida

num1 = float(input("Digite o primeiro número: "))
num2 = float(input("Digite o segundo número: "))

# Somar opçao 1
if opção == "1":
    soma = num1 + num2
    print(f"{num1} + {num2} = {num1 + num2}")

# Subtrair opção 2
elif opção == "2":
    subtrair = num1 - num2
    print(f"{num1} - {num2} = {num1 - num2}")

# Multiplicar opção 3
elif opção == "3":
    multiplicar = num1 * num2
    print(f"{num1} * {num2} = {num1 * num2}")

# Dividir opção 4
elif opção == "4":
    dividir = num1 / num2
    print(f"{num1} / {num2} = {num1 / num2}")
    if num2 == 0:
        print("Não é possível dividir por zero.")
    else:
        print("A divisão é:", num1 / num2)