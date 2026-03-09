import os
from bs4 import BeautifulSoup

pasta = r'C:\Users\vitor\Desktop\xamp\htdocs\teste'
arquivos = [f for f in os.listdir(pasta) if f.endswith('.html')]

for arquivo in arquivos:
    caminho = os.path.join(pasta, arquivo)

    with open(caminho, 'r', encoding='utf-8') as file:
        conteudo = file.read()

    soup = BeautifulSoup(conteudo, 'html.parser')
    iframe = soup.find('iframe')

    if iframe:
        print(f'{arquivo} -> encontrado')
        iframe.decompose()  # remove o iframe
        print('removido')
        # salvar o HTML atualizado
        with open(caminho, 'w', encoding='utf-8') as file:
            file.write(str(soup))  # aqui escrevemos todo o HTML atualizado
    else:
        print(f'{arquivo} -> não encontrado')
