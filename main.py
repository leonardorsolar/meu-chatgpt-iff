from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware 
from pydantic import BaseModel
from openai import OpenAI
from dotenv import load_dotenv
import os

# Carregar variáveis do arquivo .env
load_dotenv()

# Criar aplicação FastAPI
app = FastAPI(title="Meu Primeiro ChatGPT")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Permite todas as origens (desenvolvimento)
    allow_credentials=True,
    allow_methods=["*"],  # Permite todos os métodos (GET, POST, etc)
    allow_headers=["*"],  # Permite todos os headers
)

# Configurar cliente OpenAI
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# Modelo de dados para receber mensagens
class MensagemChat(BaseModel):
    mensagem: str
    modelo: str = "gpt-3.5-turbo"  # Modelo padrão (mais barato)

# Rota de teste
@app.get("/")
def inicio():
    return {
        "mensagem": "API ChatGPT está funcionando! 🚀",
        "uso": "Envie POST para /chat com sua mensagem"
    }

# Rota principal do chat
@app.post("/chat")
def conversar(dados: MensagemChat):
    try:
        # Fazer requisição para o ChatGPT
        resposta = client.chat.completions.create(
            model=dados.modelo,
            messages=[
                {
                    "role": "system",
                    "content": "Você é um assistente útil e amigável."
                },
                {
                    "role": "user",
                    "content": dados.mensagem
                }
            ],
            temperature=0.7,
            max_tokens=500
        )
        
        # Extrair e retornar a resposta
        resposta_chatgpt = resposta.choices[0].message.content
        
        return {
            "pergunta": dados.mensagem,
            "resposta": resposta_chatgpt,
            "modelo_usado": dados.modelo
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erro ao processar: {str(e)}")

