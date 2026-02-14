import os
import google.generativeai as genai
from dotenv import load_dotenv

# Carrega sua chave
load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")

if not api_key:
    print("❌ ERRO: Chave API não encontrada no arquivo .env")
else:
    print(f"🔑 Chave encontrada: {api_key[:5]}... (ocultada)")
    
    # Configura o acesso
    genai.configure(api_key=api_key)

    print("\n🔍 Buscando modelos disponíveis para sua chave...")
    try:
        # Lista tudo o que está disponível
        for m in genai.list_models():
            # Filtra apenas os modelos que geram texto (chat)
            if 'generateContent' in m.supported_generation_methods:
                print(f"✅ Disponível: {m.name}")
    except Exception as e:
        print(f"❌ Erro ao listar modelos: {e}")