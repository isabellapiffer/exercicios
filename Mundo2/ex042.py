# Desafio 042
# Refaça o desafio 035 dos triângulos, acrescentando o recurso de mostrar que
# tipo de triângulo será formado:
# - Equilátero: todos os lados iguais
# - Isósceles: dois lados iguais
# - Escaleno: todos os lados diferentes

a = int(input('Digite o primeiro numero: '))
b = int(input('Digite o segundo numero: '))
c = int(input('Digite o terceiro numero: '))

if a < b + c and b < a + c and c < a + b:
    print('Isso forma um triângulo!')
    if a == b == c:
        print('Os numeros são iguais, forma um Equilátero')
    elif a == b or a == c or c == b:
        print('Dois numeros são iguais, formam um isósceles')
    else:
        print('Todos são diferentes, formam um Escaleno')
else:
    print('Não é possivel formar um triangulo!')
