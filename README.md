# 🎯 Valorant Performance Tracker

Ferramenta em Python desenvolvida para puxar o histórico de partidas competitivas do Valorant através de API, processar estatísticas de desempenho e gerar um painel analítico no terminal, acompanhado de um gráfico dinâmico de evolução de K/D.

---

## 🛠️ Tecnologias Utilizadas

* Python 3
* Requests (Consumo de API REST)
* Pandas (Manipulação e estruturação de dados)
* Tabulate (Formatação de tabelas customizadas no terminal)
* Matplotlib (Visualização gráfica e manipulação de coordenadas para anotações dinâmicas)
* Python-Dotenv (Gerenciamento de variáveis de ambiente e segurança de credenciais)

---

## ⚙️ Como Usar

Siga o passo a passo abaixo para configurar e executar o projeto no seu computador:

### 1. Clonar o repositório
Abra o seu terminal e clone o projeto:
git clone https://github.com/Kaio-Rodrigo/valorant-performance-tracker.git
cd valorant-performance-tracker

### 2. Criar e ativar o ambiente virtual (venv)
python -m venv .venv

No Windows (PowerShell):
.venv\Scripts\Activate.ps1

No Linux / macOS:
source .venv/bin/activate

### 3. Instalar as dependências
pip install requests pandas tabulate matplotlib python-dotenv

### 4. Configurar a Chave de API
Na raiz do projeto, crie um arquivo chamado exatamente ".env" e insira a sua chave de acesso da API:
VALORANT_API_KEY=sua_chave_aqui

### 5. Configurar seu perfil no código
Abra o arquivo main.py e altere as variáveis com o seu nome de usuário e tag do Valorant:
name = "SEU_NOME"
tag = "SUA_TAG"

### 6. Executar o projeto
Com tudo configurado, basta rodar o script:
python main.py