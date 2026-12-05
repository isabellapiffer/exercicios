# Desafio 037
# Escreva um programa que leia um número inteiro qualquer e peça para o usuário
# escolher qual será a base de conversão:
# 1 - binário
# 2 - octal
# 3 - hexadecimal

numero = int(input('Digite um numero: '))
baseDeConversao = int(
    input(
        '\n Digite 1 para binário: \n Digite 2 para octal: \n Digite 3 para hexadecimal: \n'
        'Qual base de conversão você gostaria? '
    )
)

if baseDeConversao == 1:
    binario = bin(numero)
    print(binario[2:])
elif baseDeConversao == 2:
    octal = oct(numero)
    print(octal)
elif baseDeConversao == 3:
    hexadecimal = hex(numero)
    print(hexadecimal)
else:
    print('Opção inválida!')
