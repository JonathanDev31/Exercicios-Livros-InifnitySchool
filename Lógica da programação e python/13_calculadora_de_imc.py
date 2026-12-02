#Calculadora de IMC:

peso = 113.5

altura = 1.75

imc = peso / (altura * altura)

if imc < 18.5:
    print("Abaixo do peso")
elif imc <25:
    print("Peso normal")
elif imc <30.0:
    print("Sobrepeso")
else:
    print("Obesidade")

print(f"Seu IMC {imc:.2f}")