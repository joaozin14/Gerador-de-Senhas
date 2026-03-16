#IMPORTANDO MÓDULOS JÁ NATIVOS DO PYTHON
import random
import string

#ATRIBUINDO AS VÁRIAVEIS LETRAS, NÚMEROS E CARACTERES ESPECIAIS
letras, numeros, especiais = string.ascii_letters, string.digits, string.punctuation 

#CONCATENANDO TODAS AS VARIÁVEIS
todos_caracteres = letras + numeros + especiais
print(f"{todos_caracteres}")
print(f"Ao todo são {len(todos_caracteres)} caracteres\n")

#FUNÇÃO QUE PEDE PARA O USUÁRIO DIZER O TAMANHO QUE A SENHA DEVE TER
def tamanho_senha():
    tamanho_senha = int(input("Digite a quantidade de caracteres que você quer que tenha sua senha: "))
    return tamanho_senha

#GERANDO A NOVA SENHA ALEATÓRIA
senha = random.sample(todos_caracteres, tamanho_senha())
formatacao_senha = "".join(senha)

print(formatacao_senha)