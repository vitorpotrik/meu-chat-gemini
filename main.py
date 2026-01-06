from fastapi import FastAPI, HTTPException
from google import genai
from dotenv import load_dotenv
import os

# Carregar as configurações do arquivo .env
load_dotenv()

app = FastAPI()

# Configuração da API
API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise RuntimeError("GEMINI_API_KEY não encontrada no arquivo .env")

# Configurar o cliente do Google Gemini
client = genai.Client(api_key=API_KEY)

@app.post("/chat")
def chat(pergunta: str):
    try:
        # Usando o modelo que apareceu na sua lista: gemini-2.0-flash
        response = client.models.generate_content(
            model="gemini-2.0-flash-lite",
            contents=pergunta
        )
        
        # O retorno do texto no SDK novo
        return {"resposta": response.text}
        
    except Exception as e:
        print("Erro na API Gemini:", e)
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/")
def home():
    return {"mensagem": "API Online. Use /docs para testar."}