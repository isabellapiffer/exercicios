# Exercício 015
# Faça um programa que leia o comprimento do cateto oposto e do cateto adjacente
# de um triângulo retângulo. Calcule e mostre o comprimento da hipotenusa.
# NÍVEL: Difícil

import math

catetoOposto = float(input('Digite o comprimento do cateto oposto: '))
catetoAdjacente = float(input('Digite o comprimento do cateto ADjacente: '))
# raizQuadrada = math.sqrt(catetoOposto + catetoAdjacente)
hipotenusa = math.hypot(catetoOposto, catetoAdjacente)

print('A hipotenusa vai medir {:.2f}'.format(hipotenusa))
