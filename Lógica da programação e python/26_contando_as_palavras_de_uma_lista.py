#Contando as palavras de uma lista:

palavras = ['amor', 'banana', 'amor', 'solidao', 'vida', 'saudade', 'amor']

for palavra in palavras:
    contador = 0

    for repetida in palavras:
        if repetida == palavra:
            contador +=1

    if contador >1:
        print(palavra)

