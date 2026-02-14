import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

class AIClient:
    def __init__(self):
        self.llm = ChatGoogleGenerativeAI(
            model="gemini-flash-latest", 
            temperature=0.7,
            google_api_key=os.getenv("GOOGLE_API_KEY")
        )

    def generate_response(self, prompt: str) -> str:
        """Envia para o Google e limpa a resposta para retornar APENAS texto."""
        try:
            response = self.llm.invoke(prompt)
            content = response.content
            
            # CASO 1: Se já for texto puro, retorna direto
            if isinstance(content, str):
                return content
            
            # CASO 2: Se for uma lista (o problema que tivemos), vamos varrer item por item
            if isinstance(content, list):
                texto_limpo = ""
                for item in content:
                    if isinstance(item, str):
                        texto_limpo += item
                    elif isinstance(item, dict) and 'text' in item:
                        # Se for um dicionário {'type': 'text', 'text': 'Conteúdo...'}
                        texto_limpo += item['text']
                    elif hasattr(item, 'text'):
                        # Se for um objeto que tem o atributo .text
                        texto_limpo += item.text
                    else:
                        # Último recurso: converte o que tiver pra string
                        texto_limpo += str(item)
                return texto_limpo
            
            # CASO 3: Qualquer outra coisa, tenta converter pra string
            return str(content)

        except Exception as e:
            return f"Erro ao conectar com a IA: {str(e)}"