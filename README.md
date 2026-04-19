# OR-Library Flow Shop Downloader

Este projeto automatiza o download, a organização e a resolução de instâncias de problemas de *Flow Shop Scheduling* (Escalonamento em Fluxo) hospedadas na [OR-Library](https://people.brunel.ac.uk/~mastjjb/jeb/orlib/flowshopinfo.html).

## 📚 Informações sobre o Dataset

As instâncias disponibilizadas neste repositório são referências fundamentais na literatura de Pesquisa Operacional para o teste de algoritmos de otimização e heurísticas.

### 1. Benchmarks de Taillard (1993)
Grande parte das instâncias baseia-se no trabalho de **E. Taillard (1993)**:
* **Objetivo:** Minimizar o tempo total de conclusão (*makespan* ou $C_{max}$).
* **Geração:** Os tempos de processamento ($d_{ij}$) são gerados aleatoriamente com distribuição uniforme entre 1 e 99 ($U[1,99]$).
* **Dimensões:** O dataset inclui problemas de larga escala, com configurações de 5, 10 e 20 máquinas e entre 20 a 500 trabalhos (*jobs*).
* **Regras:** É um problema de permutação, onde todos os trabalhos devem passar pelas máquinas na mesma ordem (da máquina 1 à máquina $m$).

### 2. Outras Instâncias Clássicas
O arquivo `flowshop1.txt` contém 31 instâncias históricas adicionais:
* **Carlier (car1-car8):** Propostas por J. Carlier em 1978.
* **Heller (hel1-hel2):** Propostas por J. Heller em 1960.
* **Reeves (reC01-reC42):** Propostas por C. R. Reeves em 1995.

---

## 🚀 Instalação

O projeto utiliza o **uv**, um gerenciador de pacotes extremamente rápido para Python que dispensa a ativação manual de ambientes virtuais para execução.

### 1. Instalar o `uv`
Se ainda não o possui, utilize o comando apropriado para o seu sistema:

* **Windows (PowerShell):**
    ```powershell
    powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
    ```
* **macOS / Linux:**
    ```bash
    curl -LsSf https://astral.sh/uv/install.sh | sh
    ```

### 2. Configurar o Repositório
Clone o projeto e prepare o ambiente:

```bash
git clone https://github.com/fredericmenezes/orlib-flowshop.git
cd orlib-flowshop
uv add requests beautifulsoup4 ortools
```

---

## 📥 Como Baixar o Dataset

Para realizar o download automático de todas as instâncias da OR-Library para a pasta local, execute:

```bash
uv run main.py
```

O script criará a pasta `instancias_flowshop/` e guardará nela os arquivos `.txt` (como `flowshop1.txt` e `flowshop2.txt`).

---

## 🛠️ Como Usar e Testar (Otimização com Google OR-Tools)

Após o download, podes validar a integridade dos dados e testar a resolução de um problema real. O arquivo `test.py` utiliza o solver **CP-SAT** da biblioteca **Google OR-Tools** para resolver a instância `car1` (Carlier, 11 jobs e 5 máquinas).

Para rodar o teste de otimização:

```bash
uv run test.py
```

O script irá carregar os dados, modelar as restrições de precedência e não sobreposição das máquinas e procurar o *makespan* ótimo.

---

## 📂 Estrutura do Projeto

* `main.py`: Script para raspagem e download das instâncias.
* `test.py`: Script de validação e otimização usando Google OR-Tools.
* `references/`: Pasta contendo o artigo original de Taillard (1993).
* `instancias_flowshop/`: Destino dos arquivos de dados baixados.
* `pyproject.toml`: Configurações de dependências gerenciadas pelo `uv`.

---

## Referências
* BEASLEY, J. E. OR-Library. Disponível em: https://people.brunel.ac.uk/~mastjjb/jeb/orlib/flowshopinfo.html
* TAILLARD, E. Benchmarks for basic scheduling problems. *European Journal of Operational Research*, vol. 64, no. 2, pp. 278-285, 1993.
* GOOGLE. OR-Tools. Disponível em: https://developers.google.com/optimization
