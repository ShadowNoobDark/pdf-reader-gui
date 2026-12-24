# Leitor de PDF em Python (GUI)

Aplicação desktop simples em Python usando **Tkinter** para interface gráfica e **PyMuPDF (`fitz`)** para extração de texto e navegação página a página em arquivos PDF.

## Funcionalidades

- Seleção de arquivos PDF via diálogo nativo (`Abrir PDF`).
- Navegação entre páginas (`<< Anterior` e `Próxima >>`) com indicador `Página: X / Y`.
- Área de leitura com quebra de linha automática e barra de rolagem vertical.
- Fechamento seguro do documento ao trocar de arquivo ou encerrar a janela.

## Requisitos

- **Python 3.9+**
- **PyMuPDF** (`pip install -r requirements.txt`)
- **Tkinter** (em distribuições Linux baseadas em Debian/Ubuntu, pode exigir `sudo apt-get install python3-tk`).

## Instalação e execução

```bash
git clone [https://github.com/SEU_USUARIO/pdf-reader-gui.git](https://github.com/SEU_USUARIO/pdf-reader-gui.git)
cd pdf-reader-gui

python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate

pip install -r requirements.txt
python pdf_reader_gui.py
```

## Limitações conhecidas

- Extrai texto selecionável da página; não renderiza imagens/layout visual completo nem executa OCR em PDFs escaneados.
- Arquivos PDF muito grandes podem levar alguns segundos para carregar uma página específica.

## Licença e termos (MIT)

Este projeto é distribuído sob a licença **MIT** (arquivo [`LICENSE`](LICENSE)).

- **Permissões:** uso comercial, modificação, distribuição e uso privado.
- **Condições:** manter o aviso de copyright e o texto da licença MIT em cópias ou partes substanciais do software.
- **Sem garantia:** o software é fornecido "no estado em que se encontra" (`AS IS`), sem garantias de adequação ou responsabilidade por danos.

```text
MIT License

Copyright (c) 2026 ShadowNoobDark

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```
