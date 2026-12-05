# Desafio 044
# Elabore um programa que calcule o valor a ser pago por um produto,
# considerando o seu preço normal e a condição de pagamento:
# - À vista, dinheiro ou cheque: 10% de desconto
# - À vista no cartão: 5% de desconto
# - Em até 2x no cartão: preço normal
# - 3x ou mais no cartão: 20% de juros

valor_do_produto = float(input('Qual valor do produto? '))
forma_de_pagamento = str(
    input('Qual forma de pagamento? Dinheiro, cheque ou cartão? ').capitalize()
)
valor_a_vista = valor_do_produto - (valor_do_produto * 10 / 100)
valor_a_vista_cartao = valor_do_produto - (valor_do_produto * 5 / 100)
valor_parcelado_cartao = valor_do_produto + (valor_do_produto * 20 / 100)

if forma_de_pagamento == 'Dinheiro' or forma_de_pagamento == 'Cheque':
    print(f'Você tem desconto {valor_do_produto} fica por {valor_a_vista}')
elif forma_de_pagamento == 'Cartão':
    quantas_vezes = int(input('Digite em quantas vezes quer parcelar? '))
    if quantas_vezes == 1:
        print(f'Você tem desconto de 5% {valor_a_vista_cartao}')
    elif quantas_vezes == 2:
        print(f'Você não tem desconto, {valor_do_produto}')
    elif quantas_vezes >= 3:
        print(f'Você tem o acrescimo de 20%, {valor_parcelado_cartao}')
else:
    print('Forma de pagamento inválida!')
