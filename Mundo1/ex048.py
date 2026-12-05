# Exercício 048 - Verificador de meta de vendedores (setor comercial)
# Crie uma função chamada quem_bateu_meta que receba dois parâmetros: um
# dicionário de vendedores (a chave é o nome e o valor é o faturamento) e o
# valor da meta. A função deve percorrer o dicionário e mostrar
# "Vendedor [Nome] bateu a meta!" apenas para quem atingiu ou superou a meta.
# Dica: use um laço for dentro da função.
# equipe_vendas = {"João": 12000, "Maria": 9500, "Ricardo": 10000,
#                  "Fernanda": 15200, "Paulo": 5000}
# meta_objetivo = 10000
# NÍVEL: Difícil

equipe_vendas = {
    'João': 12000,
    'Maria': 9500,
    'Ricardo': 10000,
    'Fernanda': 15200,
    'Paulo': 5000,
}

meta_objetivo = 10000


def quem_bateu_meta(dic_vendedores, valor_meta):

    for nome, valor in dic_vendedores.items():
        if valor >= valor_meta:
            print(f'{nome} bateu a meta')


quem_bateu_meta(equipe_vendas, meta_objetivo)
