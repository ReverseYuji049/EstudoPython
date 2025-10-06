largura = float(input('Digite a largura da parede: '))
altura = float(input('Digite a altura da parede: '))

area = largura * altura

# litro = 2m

tinta = area / 2

print("A área da parede é {:.2f} e a quantidade de tinta necessária " \
"para pintar a parede é {:.2f}".format(area, tinta))