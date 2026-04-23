# Evitar crash
def ler_numero(mensagem):
    while True:
        try:
            valor = float(input(mensagem))
            if valor < 0:
                print("Digite um valor maior que 0\n")
            else:
                 return valor
        except ValueError:
            print("Valor inválido. Por favor, digite um número válido.\n")

# Detalhes
print("= " * 30)
print("=== Calculadora de IMC ===")
print("= " * 30)

# Solicitar dados de usuario
peso = ler_numero("Digite seu peso: (kg) ")
altura = ler_numero("Digite sua altura: (metros) ")

# Calcular IMC
imc = peso / (altura ** 2)

if imc < 18.5:
    classificacao = "Abaixo do peso"
elif imc >= 18.5 and imc < 25:
    classificacao = "Peso normal"
elif imc >= 25 and imc < 30:
    classificacao = "Sobrepeso"
else:
    classificacao = "Obesidade"

# Exibir resultado
print("Seu IMC é:", round(imc, 2))
print("Classificação:", classificacao)
print("=" * 30)