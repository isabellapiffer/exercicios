# Exercício 045 - Padronizador de nomes de produtos (setor de e-commerce)
# Muitas vezes, os nomes dos produtos entram no sistema de qualquer jeito
# (ex: "iPHonE 13", " macbook air "). Crie uma função chamada padronizar_texto
# que receba uma string como parâmetro e retorne esse texto sem espaços extras
# nas pontas e com a primeira letra de cada palavra maiúscula (formato de
# título). Teste a função com uma lista de nomes bagunçados:
# produtos_baguncados = [" iphone 13 ", "MACBOOK PRO ", " aIrPoDs Pro",
#                        "iPad mini ", " caixa de som bluetooth "]
# NÍVEL: Difícil

produtos_baguncados = [
    'Iphone 13',
    'MACBOOK PRO',
    'AiRPoDs PrO',
    'iPad mini',
    'caixa de som bluetooth ',
]


def padronizar_texto(texto):
    texto_padronizado = texto.strip().title()
    return texto_padronizado


produtos_padronizados = []

for texto in produtos_baguncados:
    texto_arrumado = padronizar_texto(texto)
    produtos_padronizados.append(texto_arrumado)

print(produtos_padronizados)
