# Exercício 007
# Leia a largura e a altura de uma parede e mostre quantos litros de tinta são
# necessários para pintá-la, sabendo que cada litro pinta 2 m².
# NÍVEL: Fácil

largura = float(input('Digite qual é a largura da parede: '))
altura = float(input('Digite qual é a altura da parede: '))
areaDaParede = largura * altura
tinta = areaDaParede / 2

print('precisa de {:.2f} litros de tinta '.format(tinta))
