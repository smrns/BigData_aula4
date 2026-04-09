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
# -------------------------------------------------------------------------------------------------
    
# Exemplo IFs encadeados (09/04/2026)
nota = float(input('Digite sua nota: '))

if nota >= 9:
    print('Conceito A!!!')
elif nota >= 7:
    print('Conceito B!!!')
elif nota >= 5:
    print('Conceito C!!!')
elif nota >= 3:
    print('Conceito D!!!')
else:
    print('Conceito E!!!')
# --------------------------------------------------------------------------------------------------

# Aqui ele analisa todas as condições, IFs não encadeados (09/04/2026)
nota = float(input('Digite sua nota: '))

if nota >= 9:
    print('Conceito A!!!')

if nota >= 7:
    print('Conceito B!!!')

if nota >= 5:
    print('Conceito C!!!')

if nota >= 3:
    print('Conceito D!!!')
else:
    print('Conceito E!!!')
# ---------------------------------------------------------------------------------------------------
    
# IFs aninhados (09/04/2026)
nota = float(input('Digite sua nota: '))
frequencia = float(input('Digite sua frequência: '))

if nota >= 7:
    # aprovado por nota, mas precisa ter frequência
    if frequencia >= 75:
        print('Aluno aprovado por nota e frequência!!!')
    else:
        print('Reprovado por frequência baixa')
else:
    print('Reprovado por nota baixa.')
