
# OR-Library Flow Shop Downloader

Este projeto automatiza o download e a organização das instâncias de problemas de *Flow Shop Scheduling* hospedadas na [OR-Library](https://people.brunel.ac.uk/~mastjjb/jeb/orlib/flowshopinfo.html).

## 📚 Informações sobre o Dataset

As instâncias disponibilizadas neste repositório seguem os benchmarks propostos por **E. Taillard (1993)** no artigo *"Benchmarks for basic scheduling problems"*. Esses problemas são amplamente utilizados na literatura de Pesquisa Operacional para testar algoritmos de otimização e heurísticas.

### Características das Instâncias:
* **Problema:** *Permutation Flow Shop Scheduling* ($F||C_{max}$).
* **Objetivo:** Minimizar o tempo total de execução (*makespan*).
* **Tempos de Processamento:** Valores inteiros gerados aleatoriamente entre **1 e 99** (distribuição uniforme $U[1,99]$).
* **Configurações:** O dataset cobre problemas de larga escala com:
    * **Máquinas:** 5, 10 e 20 máquinas.
    * **Trabalhos (Jobs):** Variando de 20 a 500 trabalhos.
* **Regras:** Cada trabalho deve passar pelas máquinas na ordem $1, 2, \dots, m$. A sequência de trabalhos é a mesma para todas as máquinas (sequenciamento por permutação).

---

## 🚀 Instalação

Este projeto utiliza o **uv**, um gerenciador de pacotes extremamente rápido para Python.

### 1. Instalar o `uv`
Se ainda não possui o `uv`, instale-o com o comando abaixo:

* **Windows (PowerShell):**
    ```powershell
    powershell -c "irm https://astral.sh/uv/install.ps1 | iex"
    ```
* **macOS / Linux:**
    ```bash
    curl -LsSf https://astral.sh/uv/install.sh | sh
    ```

### 2. Configurar o Repositório
Clone o projeto para sua máquina local:

```bash
git clone https://github.com/fredericmenezes/orlib-flowshop.git
cd orlib-flowshop
```

---

## 📥 Como Baixar o Dataset

Para baixar automaticamente todas as instâncias de *flow shop* da OR-Library, execute o comando:

```bash
uv run main.py
```

O script irá criar uma pasta chamada `instancias_flowshop/` e salvar todos os arquivos `.txt` nela.

---

## 🛠️ Como Usar e Testar

Após o download, você pode verificar se os arquivos foram baixados corretamente usando o script de teste:

```bash
uv run test.py
```

Este script verificará a existência da pasta de destino e contará quantos arquivos foram salvos com sucesso.

---

## Referências
* BEASLEY, J. E. OR-Library. Disponível em: https://people.brunel.ac.uk/~mastjjb/jeb/orlib/flowshopinfo.html
* TAILLARD, E. Benchmarks for basic scheduling problems. *European Journal of Operational Research*, vol. 64, no. 2, pp. 278-285, 1993. DOI: 10.1016/0377-2217(93)90182-M

---

