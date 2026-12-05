# Exercício 041 - Reajuste geral de preços (setor comercial)
# Devido à inflação, a empresa decidiu aumentar o preço de todos os seus produtos
# em um percentual decidido pelo usuário. O catálogo atual é:
# precos = {"celular": 1500, "tablet": 2500, "notebook": 5000}
# - Peça ao usuário para digitar o percentual de aumento (ex: 10 para 10%).
# - Use um laço para atualizar cada preço dentro do dicionário.
# - Ao final, mostre o novo catálogo de preços formatado.
# NÍVEL: Difícil

precos = {'celular': 1500, 'tablet': 2500, 'notebook': 5000}

percentual_de_aumento = int(input('Digite o percentual de aumento: '))

for item, preco in precos.items():
    valor_atualizado = preco + (preco * percentual_de_aumento / 100)
    print(f'Item: {item}: {valor_atualizado}')
