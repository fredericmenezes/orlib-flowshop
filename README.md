# OR-Library Flow Shop Downloader

Este projeto automatiza o download de instâncias de problemas de *Flow Shop* da [OR-Library](https://people.brunel.ac.uk/~mastjjb/jeb/orlib/flowshopinfo.html), utilizando o trabalho de E. Taillard (1993) como referência para os benchmarks de larga escala.

## 🚀 Como Instalar e Executar

Este projeto utiliza o **uv**, um gerenciador de pacotes e projetos Python extremamente rápido. Siga os passos abaixo:

### 1. Instalar o `uv`

Escolha o comando de acordo com o seu sistema operacional:

* **macOS / Linux:**
    ```bash
    curl -LsSf [https://astral.sh/uv/install.sh](https://astral.sh/uv/install.sh) | sh
    ```
* **Windows (PowerShell):**
    ```powershell
    powershell -c "irm [https://astral.sh/uv/install.ps1](https://astral.sh/uv/install.ps1) | iex"
    ```

### 2. Configurar o Projeto

Clone o repositório e entre na pasta:

```bash
git clone [https://github.com/fredericmenezes/orlib-flowshop.git](https://github.com/fredericmenezes/orlib-flowshop.git)
cd orlib-flowshop