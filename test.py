import os

def verificar_projeto():
    folder = "instancias_flowshop"
    print("--- Verificação do Projeto OR-Library Flow Shop ---")
    
    # Verifica se a pasta existe
    if not os.path.exists(folder):
        print(f"[ERRO] A pasta '{folder}' não foi encontrada. Execute 'uv run main.py' primeiro.")
        return
    
    # Lista os arquivos .txt
    arquivos = [f for f in os.listdir(folder) if f.endswith(".txt")]
    
    if len(arquivos) > 0:
        print(f"[SUCESSO] A pasta '{folder}' foi localizada.")
        print(f"[INFO] Total de instâncias baixadas: {len(arquivos)}")
        print(f"[INFO] Exemplo de arquivos: {arquivos[:3]}...")
    else:
        print(f"[AVISO] A pasta '{folder}' existe, mas não contém arquivos .txt.")

if __name__ == "__main__":
    verificar_projeto()