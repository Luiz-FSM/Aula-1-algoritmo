# Escreva um algoritmo que calcule a tabuada de um número digitado pelo usuário.

num = float(input("Digite um número para ver a tabuada: "))

print(f"Tabuada de {num}")
for i in range(1, 11):
    resultado = num * i
    print(f"{num} x {i} = {resultado}")
