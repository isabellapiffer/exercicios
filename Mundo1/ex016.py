# Exercício 016
# Leia um ângulo em graus e mostre o seno, o cosseno e a tangente dele.
# NÍVEL: Difícil

from math import radians, sin, cos, tan

angulo = float(input('Digite o ângulo: '))
conversao = radians(angulo)
seno = sin(conversao)
cosseno = cos(conversao)
tangente = tan(conversao)

print('seno {:.2f}, cosseno {:.2f}, tangente {:.2f}'.format(seno, cosseno, tangente))
