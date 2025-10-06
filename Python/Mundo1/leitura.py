resposta = input("Digite algo: ")
print("O tipo primitivo desse valor é", type(resposta)) #verifica o tipo
print("Só tem espaços?", resposta.isspace()) #tem espaços
print("É um número?", resposta.isnumeric()) #é um número
print("É alfabético?", resposta.isalpha()) #alfabético
print("É alfanumérico?", resposta.isalnum()) #alfanumérico
print("Está em letras maiúsculas?", resposta.isupper()) #letras maiúsculas
print("Está em letras minúsculas?", resposta.islower()) #letras minúsculas
print("Está capitalizada(começa maiúscula)?", resposta.istitle()) #capitalizada

