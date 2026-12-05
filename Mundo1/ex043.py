# Exercício 043 - Controle de acesso ao sistema (setor de segurança)
# Você tem uma lista de e-mails de administradores:
# admins = ["ana@empresa.com", "guilherme@empresa.com", "felipe@empresa.com"]
# Crie um programa que peça o e-mail do usuário. O programa deve:
# - padronizar o e-mail (letras minúsculas e sem espaços);
# - verificar se o e-mail está na lista de admins;
# - se estiver, mostrar: "Acesso liberado! Bem-vindo ao painel de controle";
# - caso contrário, mostrar:
#   "Acesso negado. Você não tem permissões de administrador".
# NÍVEL: Difícil

adminis = [
    'ANAmaria@empresa.  com',
    'ana@empresa.com',
    'guilherme@empresa.com',
    'felipe@empresa.com',
    'Sooooooouisabell a @gmail.com',
]

adminis_padronizados = []

for item in adminis:
    adminis_padronizados.append(item.lower().replace(' ', ''))

email_usuario = str(input('Digite seu e-mail: ')).lower().replace(' ', '')

if email_usuario in adminis_padronizados:
    print('Você tem acesso')
else:
    print('Você não tem acesso')
