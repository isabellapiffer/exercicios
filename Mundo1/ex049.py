# Exercício 049 - Conversor de moeda interativo (setor de importação)
# A empresa precisa converter preços de uma lista em dólar para real.
# - Crie uma função chamada converter_para_real que receba um preço em dólar e
#   a cotação do dia, e retorne o valor em real.
# - Crie uma segunda função chamada processar_lista_precos que receba uma lista
#   de preços em dólar e a cotação. Dentro dela, use a primeira função para
#   calcular o valor de cada item e mostre: "O item custa R$[valor]".
# Teste com a lista precos_usd = [100, 50, 250] e a cotação de 5.20.
# NÍVEL: Difícil

precos_usd = [100, 50, 250]
cotacao = 5.20


def converter_para_real(dolar, cotacao):
    conversao = dolar * cotacao
    return conversao


def processar_lista_precos(preco_em_dolar, cotacao):

    for valor in preco_em_dolar:
        print(f'O item custa R${converter_para_real(valor, cotacao):.2f}')


processar_lista_precos(precos_usd, cotacao)
