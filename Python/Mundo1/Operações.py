n1 = int(input('Digite um número: '))
n2 = int(input('Digite outro número: '))
s = n1 + n2
sub = n1 - n2
m = n1 * n2
d = n1 / n2
di = n1 // n2
r = n1 % n2
pot = n1 ** n2

print('A soma de {} e {} é igual a {}.'.format(n1, n2, s))
print('A subtração de {} e {} é igual a {}.'.format(n1, n2, sub))
print('A multiplicação de {} e {} é igual a {}.'.format(n1, n2, m))
print('A divisão de {} e {} é igual a {:.1f}.'.format(n1, n2, d), end=' >>> ') #:.1f limita a 1 casa decimal
print('A divisão inteira de {} e {} é igual a {}.'.format(n1, n2, di), end=' ')
print('O resto da divisão de {} e {} é igual a {}.'.format(n1, n2, r),)
print('A potência de {} elevado a {} é igual a {}.'.format(n1, n2, pot))

