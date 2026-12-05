# Exercício 046 - Calculadora de Imposto Sobre Serviço, ISS (setor fiscal)
# Crie uma função chamada calcular_iss que receba o valor de um serviço:
# - se o valor for maior que R$ 5.000,00, a taxa é de 5%;
# - caso contrário, a taxa é de 3%.
# A função deve retornar o valor do imposto (e não o valor total). Depois, use
# essa função para calcular o imposto de uma nota de R$ 8.000,00 e de outra de
# R$ 2.000,00, mostrando os resultados.
# NÍVEL: Difícil


def calcular_iss(valor):
    if valor > 5000:
        taxa = valor * 5 / 100
    else:
        taxa = valor * 3 / 100
    return taxa


calcular1 = 8000
calcular2 = 2000

print(calcular_iss(calcular1))
print(calcular_iss(calcular2))
