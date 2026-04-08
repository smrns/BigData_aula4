compra = float(input('Qual é o valor da sua compra? R$ '))

if compra > 250:
    desconto = compra * 0.16
    novo_valor = compra - desconto
    print(f'O valor final com 16% de desconto é de R$ {novo_valor}')
else:
    print(f'O valor final sem desconto é de R$ {compra}')