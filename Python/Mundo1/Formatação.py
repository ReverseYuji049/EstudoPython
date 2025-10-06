nome = input('Qual o seu nome artístico? ')
print('Prazer em te conhecer, {}!'.format(nome))

print('Prazer em te conhecer, {:20}!'.format(nome)) #20 espaços
print('Prazer em te conhecer, {:>20}!'.format(nome)) #alinha à direita
print('Prazer em te conhecer, {:<20}!'.format(nome)) #alinha à esquerda
print('Prazer em te conhecer, {:^20}!'.format(nome)) #alinha ao centro

print('Prazer em te conhecer, {:=^20}!'.format(nome)) #alinha ao centro com '='
print('Prazer em te conhecer, {:*^20}!'.format(nome)) #alinha ao centro com '*'
print('Prazer em te conhecer, {:!^20}!'.format(nome)) #alinha ao centro com '!'
print('Prazer em te conhecer, {:~^20}!'.format(nome)) #alinha ao centro com '~'

