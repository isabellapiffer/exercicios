# Exercício 011
# Leia uma temperatura em graus Celsius e converta para Fahrenheit.
# NÍVEL: Fácil

c = float(input('Informe a temperatura em Celsius: '))
conversao = c * 9 / 5 + 32

print('O valor de {} em Farentheineriner {}'.format(c, conversao))
