import requests
import json

# 1. Endereço da sua API (verifique se o uvicorn está rodando!)
url = "http://127.0.0.1:8000/api/chat"

# 2. O dado que vamos enviar (com CPF fake para testar o bloqueio)
payload = {
    "texto": "Analise o crédito para Roberto, CPF 111.222.333-44, que ganha 10 mil reais."
}

print("⏳ Enviando mensagem para o Cofre de IA...")

try:
    # 3. Faz a requisição POST
    response = requests.post(url, json=payload)
    
    if response.status_code == 200:
        dados = response.json()
        
        print("\n" + "="*50)
        print("🛡️  RELATÓRIO DO FIREWALL DE PRIVACIDADE")
        print("="*50)
        
        print(f"\n1️⃣  TEXTO ORIGINAL:\n   {dados['1_texto_original']}")
        
        print(f"\n2️⃣  COFRE (DADOS SENSÍVEIS CAPTURADOS):")
        for tag, valor in dados['2_cofre_gerado'].items():
            print(f"   🔑 {tag} -> {valor}")
            
        print("\n" + "-"*50)
        print("🤖 RESPOSTA FINAL (Formatada):")
        print("-"*50)
        
        # O PULO DO GATO: O Python vai ler o \n e pular a linha de verdade aqui
        texto_final = dados['5_texto_final_usuario']
        print(texto_final)
        
        print("\n" + "="*50)
        
    else:
        print(f"❌ Erro na API: {response.text}")

except Exception as e:
    print(f"❌ O servidor está desligado? Erro: {e}")