# Primeira estrutura If
idade = int(input('Digite sua idade: '))

if idade >= 18:
    print('Você é adulto')
else:
    print('Você não é adulto')
# -------------------------------------------------------------------
    
pontos = int(input('Informe a sua quantidade de pontos: '))

if pontos >= 100:
    print('Pontuação excelente!!!')
elif pontos >= 50:
    print('Pontuação boa!!!')
elif pontos >= 25:
    print('Pontuação ruim!!!')
else: 
    print('Pratique mais!!!')
# --------------------------------------------------------------------
    
# Operadores AND e OR
usuario = input('Digite seu usuario: ')
senha = input('Digite sua senha: ')

if usuario == 'admin' and senha == "1234":
    print('Login realizado com sucesso!!!')
else: 
    print('Usuário ou senha incorretos!!!')


usuario = input('Digite seu usuario: ')
senha = input('Digite sua senha: ')


# Aqui o OR vai validar quando uma condicao estiver certa independente das demais estarem erradas
usuario = input('Digite seu usuario: ')
senha = input('Digite sua senha: ')
if usuario == 'admin' or senha == "1234": 
    print('Login realizado com sucesso!!!')
else: 
    print('Usuário ou senha incorretos!!!')
