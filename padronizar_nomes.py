with open("nomes.txt", "r", encoding='utf-8')as arquivo_nomes:
    nomes = arquivo_nomes.readlines()

with open("nomes_padronizados.txt", "w", encoding='utf-8') as arquivo_saida:   
    for nome in nomes:
        arquivo_saida.write(nome.upper())
        print(nome)