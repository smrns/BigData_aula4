# O .lower() coloca todas as letras em minusculo / .upper() coloca todas as letras em maiusculo
compra = float(input('Qual é o valor da sua compra? R$ '))
forma_de_pagamento = input('Qual será a forma de pagamento? ').lower()

if compra > 250 and forma_de_pagamento == 'à vista':
    desconto = compra * 0.16
    novo_valor = compra - desconto
    print(f'O valor final com 16% de desconto é de R$ {novo_valor}')

else:
    print(f'O valor final sem desconto é de R$ {compra}')