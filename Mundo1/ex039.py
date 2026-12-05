# Exercício 039 - Verificação de estoque crítico (setor de logística)
# Dada a lista de produtos
# estoque_produtos = ["monitor", "teclado", "mouse", "headset", "gabinete"]
# e a lista correspondente de quantidades
# estoque_quantidades = [5, 12, 2, 8, 15],
# o estoque mínimo para qualquer item é de 8 unidades. Crie um programa que
# percorra as listas e, para cada item abaixo do mínimo, mostre:
# "ALERTA: O produto [nome] está com apenas [quantidade] unidades no estoque!"
# NÍVEL: Difícil

estoque_produtos = ['monitor', 'teclado', 'mouse', 'headset', 'gabinete']
estoque_quantidades = [5, 12, 2, 8, 15]

estoque_completo = dict(zip(estoque_produtos, estoque_quantidades))

print(estoque_completo)

for produto, quantidade in estoque_completo.items():
    if quantidade < 8:
        print(
            f'Os produtos {produto}, estão com estoque baixo com apenas {quantidade} unidades.'
        )
