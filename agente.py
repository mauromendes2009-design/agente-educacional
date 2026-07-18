#Importando os frameworks necessários para o projeto
from agno.agent import Agent
from agno.models.openai import OpenAIChat
from dotenv import load_dotenv

#Ler o .env
load_dotenv()

agente = Agent(
    model=OpenAIChat(id="gpt-4o-mini"),
    description="você é um professo de inglês",
    markdown=True
)

while True:
    pergunta = input("peça ao professor de inglês: ")
    if pergunta.lower() == "sair":
        print("encerreando agente 🤖")
        break
    else:
        agente.print_response(pergunta)