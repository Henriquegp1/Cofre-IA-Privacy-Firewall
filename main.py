from fastapi import FastAPI
from pydantic import BaseModel
from core.firewall_app import PrivacyFirewall

# Cria a API e já dá um título bonito para a documentação
app = FastAPI(
    title="Cofre de IA - Enterprise Privacy Firewall",
    description="API para sanitização de dados sensíveis (LGPD) antes do envio para LLMs."
)

# Instancia o nosso Gerente
firewall = PrivacyFirewall()

# Define o formato de dados que a API espera receber (um JSON com o campo 'texto')
class UserInput(BaseModel):
    texto: str

# Cria a rota POST para o nosso chat
@app.post("/api/chat")
async def chat_with_firewall(user_input: UserInput):
    # Passa o texto do usuário para o Gerente processar
    resultado = firewall.process_text(user_input.texto)
    return resultado