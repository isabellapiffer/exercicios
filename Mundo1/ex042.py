# Exercício 042
# Pergunte quanto a pessoa quer investir e sugira um investimento pelo valor:
# - acima de R$ 5.000,00: perfil arrojado (Ações);
# - acima de R$ 1.000,00: perfil iniciante (Tesouro Direto).
# NÍVEL: Intermediário

investimento = float(
    input('Qual valor deseja investir? R$: ').replace('R$', '').replace(',', '')
)

if investimento > 5000:
    print('Perfil arrojado: SUgerimos Ações')
elif investimento > 1000:
    print('Perfil iniciante: Sugerimos Tesouro Direto.')
