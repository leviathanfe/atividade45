# Controle de Temperatura de Servidores
# Leia 5 temperaturas e mostre a média delas.
# Use um laço para fazer as leituras e cálculos.

temperaturas = 0.0

for i in range(1,6):
    temp = float(input(f"Insira a temperatura {i}: "))
    temperaturas += temp

print(f"A média de temperatura é: {temperaturas / 5}")

