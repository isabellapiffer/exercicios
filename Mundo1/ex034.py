# Exercício 034
# Desenvolva um programa que leia o comprimento de três retas e diga ao usuário
# se elas podem ou não formar um triângulo.
# NÍVEL: Difícil

lado1 = float(input('Digite o primeiro valor: '))
lado2 = float(input('Digite o segundo valor: '))
lado3 = float(input('Digite o terceiro valor: '))

soma1 = lado2 + lado3
soma2 = lado1 + lado3
soma3 = lado1 + lado2

if lado1 < soma1 and lado2 < soma2 and lado3 < soma3:
    print('Com essas medidas, é possivel formar um triangulo.')
else:
    print('Não é possivel formar um triangulo.')
