# Exercício 023
# Leia o nome de uma cidade e diga se ela começa com a palavra 'Santo'.
# NÍVEL: Intermediário

cidade = str(input('Digite o nome da sua cidade: '))

if cidade.split()[0].upper() == 'SANTO':
    print('True')

else:
    print('A cidade não começa com santo')

# Outra forma:
cidade = str(input('Digite o nome da sua cidade: ')).strip()
print(cidade[:5].upper() == 'SANTO')
