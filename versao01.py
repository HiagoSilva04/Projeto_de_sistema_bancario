def validacao_nome(nome):
    novo = nome.replace(' ', '')
    print(novo)
    if len(novo) >= 8:
        if novo.isalpha():
            if novo[0].isupper():
                return True 
            
    return False 

def main():
    while True:
        n = input('Qual o seu nome: ')
        if validacao_nome(n) == True :
            print('Seu nome está correto!')
            break
        else:
            print('Nome incorreto.... Tente novamente!')

main()
