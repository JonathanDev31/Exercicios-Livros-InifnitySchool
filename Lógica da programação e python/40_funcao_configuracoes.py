#Função configurações:

def configuracoes(marca, modelo, preco, status):

    print(f"""
    Marca: {marca}
    Modelo: {modelo}
    Preço: R$ {preco:.3f}
    Ligado: {status}""")

configuracoes("Sony", "Ps5", 5.000, "On")
