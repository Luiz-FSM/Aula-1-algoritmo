# Faça um programa que leia dois números e mostre qual é o maior

def qual_maior(a, b):

    if a>b:
        return a
    if b>a:
        return b
    else:
        return "Os números são iguais."

a = float(input("Qual o primeiro número? "))
b = float(input("Qual o segundo número? "))

result = qual_maior(a, b)

print(f"A resposta é {result}")