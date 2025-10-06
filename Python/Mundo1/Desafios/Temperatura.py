c = float(input('Informe o valor da tempeura em °C: '))

f = (9/5 * c) + 32
k = c + 273.15

print("O valor de {:.1f} em Fahrenheit é {:.1f} e em Kelvin é {:.1f}.".format(c, f, k))