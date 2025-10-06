valor = float(input('Digite quantos reais você possui em sua carteira: '))
valor2 = float(input('Enter how many dollars you have in your wallet: '))
dolar = valor / 5.32
reais = valor * 5.32

print('Você pode comprar {:.2f} dólares.'.format(dolar))
print('Você pode comprar {:.2f} reais.'.format(reais))