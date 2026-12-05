# Exercício 044 - Cálculo de desconto progressivo (setor de vendas)
# Um e-commerce aplica descontos automáticos no carrinho. Crie um programa que
# receba o valor total da compra e aplique a seguinte lógica:
# - acima de R$ 500,00: 15% de desconto;
# - acima de R$ 200,00: 10% de desconto.
# (As regras não estavam escritas no enunciado original; foram tiradas do código.)
# NÍVEL: Intermediário

valor_total = int(input('Digite o valor total da compra: R$'))

if valor_total > 500:
    desconto_15 = valor_total - (valor_total * 15 / 100)
    print('Você ganhou 15% de desconto')
    print(f'O valor total foi de R${desconto_15:.2f}')
elif valor_total > 200 < 500:
    desconto_10 = valor_total - (valor_total * 10 / 100)
    print('Você ganhou 10% de desconto')
    print(f'O valor total foi de R${desconto_10:.2f}')
