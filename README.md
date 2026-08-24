# file-organizer-python
Script em Python que organiza automaticamente a pasta de downloads agrupando arquivos por categoria e extensão.

# 📁 Organizador Automático de Downloads em Python

Um script simples e eficiente em Python que varre a pasta de Downloads do computador e organiza automaticamente todos os arquivos em subpastas categorizadas por tipo (Documentos, Imagens, Vídeos, Áudios, etc.).

---

## 🚀 Funcionalidades

- **Categorização Automática:** Separa arquivos por extensão (`.pdf`, `.png`, `.mp4`, etc.).
- **Criação Dinâmica de Pastas:** Cria as pastas de destino apenas se houver arquivos para mover.
- **Lixeira "Outros":** Arquivos com extensões desconhecidas são movidos para uma pasta genérica.
- **Segurança:** Ignora subpastas já existentes para evitar loops de organização.

---

## 🛠️ Tecnologias Utilizadas

- **[Python 3](https://www.python.org/):** Linguagem principal do projeto.
- **`os` (Biblioteca nativa):** Manipulação de caminhos, diretórios e checagem de arquivos.
- **`shutil` (Biblioteca nativa):** Movimentação de arquivos no sistema operacional.

---

## 💻 Como Executar o Projeto

### Pré-requisitos
Ter o **Python 3** instalado em sua máquina.

### Passo a Passo

1. **Clone o repositório:**
   ```bash
   git clone [https://github.com/DIASTX15/file-organizer-python.git](https://github.com/DIASTX15/file-organizer-python.git)
