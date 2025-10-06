valor = float(input('Digite o preço do produto: '))

desconto = valor * 0.05
novoValor = valor - desconto

print('O novo valor do produto é {:.2f}'.format(novoValor))