# 🤖 Professor de Inglês com IA

Um projeto simples desenvolvido em **Python** utilizando o framework **Agno** e a API da **OpenAI** para criar um agente conversacional que atua como um professor de inglês.

O usuário pode fazer perguntas sobre gramática, vocabulário, pronúncia, tradução e outros temas relacionados ao idioma inglês diretamente pelo terminal.

---

## 📋 Funcionalidades

* Agente de IA especializado em inglês.
* Conversa interativa pelo terminal.
* Utiliza o modelo **GPT-4o Mini** da OpenAI.
* Respostas formatadas em Markdown.
* Encerramento da aplicação digitando `sair`.

---

## 🛠️ Tecnologias Utilizadas

* Python 3.10+
* Agno
* OpenAI API
* python-dotenv

---

## 📁 Estrutura do Projeto

```text
projeto/
│
├── .env
├── main.py
├── requirements.txt
└── README.md
```

---

## ⚙️ Instalação

### 1. Clone o repositório

```bash
git clone https://github.com/seu-usuario/seu-repositorio.git
```

Entre na pasta do projeto:

```bash
cd seu-repositorio
```

---

### 2. Crie um ambiente virtual (opcional, mas recomendado)

Windows

```bash
python -m venv venv
venv\Scripts\activate
```

Linux/macOS

```bash
python3 -m venv venv
source venv/bin/activate
```

---

### 3. Instale as dependências

```bash
pip install agno openai python-dotenv
```

Ou utilize:

```bash
pip install -r requirements.txt
```

---

## 🔑 Configuração

Crie um arquivo chamado `.env` na raiz do projeto:

```env
OPENAI_API_KEY=sua_chave_da_openai
```

Substitua `sua_chave_da_openai` pela sua chave de API da OpenAI.

---

## ▶️ Executando o Projeto

Execute:

```bash
python main.py
```

O terminal exibirá:

```text
peça ao professor de inglês:
```

Digite qualquer pergunta em inglês ou português.

Exemplo:

```text
peça ao professor de inglês:
Como se diz "bom dia" em inglês?
```

Para encerrar:

```text
sair
```

---

## 💻 Exemplo de Uso

```text
peça ao professor de inglês:
Explique quando usar "since" e "for".

Professor:
"Since" é usado para indicar o momento em que algo começou...

peça ao professor de inglês:
sair

encerrando agente 🤖
```

---

## 📦 Dependências

* agno
* openai
* python-dotenv

---

## 🚀 Possíveis Melhorias

* Histórico de conversas.
* Correção automática de textos.
* Exercícios de gramática.
* Testes de vocabulário.
* Tradução de frases.
* Pronúncia com áudio.
* Interface gráfica (Tkinter, Streamlit ou Web).

---

## 👨‍💻 Autor

Desenvolvido como um projeto de estudo para utilização de Agentes de IA com Python e OpenAI.

---

## 📄 Licença

Este projeto é disponibilizado para fins de estudo e aprendizado.
