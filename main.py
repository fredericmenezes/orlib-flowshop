import os
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin

def baixar_instancias_flowshop():
    # URL base do diretório da OR-Library
    base_url = "https://people.brunel.ac.uk/~mastjjb/jeb/orlib/files/"
    
    # Nome da pasta local onde os arquivos serão salvos
    pasta_destino = "instancias_flowshop"
    
    # Cria a pasta se ela não existir
    os.makedirs(pasta_destino, exist_ok=True)
    print(f"Diretório de destino: '{pasta_destino}'\n")

    try:
        # Faz a requisição para obter o HTML da página
        print("Acessando a página da OR-Library...")
        resposta = requests.get(base_url)
        resposta.raise_for_status() # Verifica se houve erro na requisição
    except requests.exceptions.RequestException as e:
        print(f"Erro ao acessar a URL: {e}")
        return

    # Analisa o HTML da página
    soup = BeautifulSoup(resposta.text, 'html.parser')
    
    # Encontra todos os links (tags <a>)
    links = soup.find_all('a')
    
    # Filtra os links que contêm a palavra "flowshop"
    # Nota: Caso precise de instâncias específicas com outro padrão de nome (ex: "tai" para Taillard), 
    # basta alterar a string "flowshop" abaixo.
    arquivos_alvo = [link.get('href') for link in links if link.get('href') and 'flowshop' in link.get('href').lower()]

    if not arquivos_alvo:
        print("Nenhum arquivo com o nome 'flowshop' foi encontrado.")
        return

    print(f"Encontrados {len(arquivos_alvo)} arquivos. Iniciando o download...\n")

    # Baixa cada arquivo encontrado
    for nome_arquivo in arquivos_alvo:
        url_arquivo = urljoin(base_url, nome_arquivo)
        caminho_local = os.path.join(pasta_destino, nome_arquivo)
        
        print(f"Baixando: {nome_arquivo}...", end=" ")
        
        try:
            # Faz o download do arquivo
            resposta_arquivo = requests.get(url_arquivo)
            resposta_arquivo.raise_for_status()
            
            # Salva o conteúdo no disco local
            with open(caminho_local, 'wb') as f:
                f.write(resposta_arquivo.content)
            print("OK!")
            
        except requests.exceptions.RequestException as e:
            print(f"Erro! ({e})")

    print("\nTodos os downloads foram concluídos com sucesso!")

if __name__ == "__main__":
    baixar_instancias_flowshop()