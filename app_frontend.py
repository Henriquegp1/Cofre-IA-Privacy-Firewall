import streamlit as st
import requests

# Configuração da Página
st.set_page_config(page_title="Cofre de IA - Privacy Firewall", page_icon="🛡️")

# Título e Subtítulo
st.title("🛡️ Enterprise AI Privacy Firewall")
st.markdown("""
**Status:** :green[Sistema Online] | **Modo:** :lock: Blindado (LGPD)
***
Este sistema intercepta seus dados, remove informações sensíveis (CPFs, Nomes), 
envia para a IA de forma anônima e restaura os dados na volta. **A IA nunca vê seus dados reais.**
""")

# Inicializa o histórico do chat se não existir
if "messages" not in st.session_state:
    st.session_state.messages = []

# Mostra as mensagens antigas na tela
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Caixa de entrada do usuário
if prompt := st.chat_input("Digite algo com dados sensíveis (Ex: Analise o CPF 123.456.789-00..."):
    
    # 1. Mostra a mensagem do usuário na tela
    st.chat_message("user").markdown(prompt)
    st.session_state.messages.append({"role": "user", "content": prompt})

    # 2. Conecta com o nosso Backend (FastAPI)
    with st.chat_message("assistant"):
        with st.status("🔒 Processando com Segurança...", expanded=True) as status:
            st.write("1. Detectando dados sensíveis (PII)...")
            
            try:
                # Chama sua API local
                response = requests.post("http://127.0.0.1:8000/api/chat", json={"texto": prompt})
                
                if response.status_code == 200:
                    dados = response.json()
                    
                    # Mostra o "Cofre" para o usuário ver a mágica acontecendo
                    st.write("2. Dados mascarados encontrados:")
                    st.json(dados["2_cofre_gerado"])
                    
                    st.write("3. Enviando texto seguro para IA:")
                    st.code(dados["3_texto_enviado_para_ia"])
                    
                    status.update(label="✅ Resposta Recebida e Descriptografada!", state="complete", expanded=False)
                    
                    # Mostra a resposta final
                    resposta_final = dados["5_texto_final_usuario"]
                    st.markdown(resposta_final)
                    
                    # Salva no histórico
                    st.session_state.messages.append({"role": "assistant", "content": resposta_final})
                
                else:
                    status.update(label="❌ Erro na API", state="error")
                    st.error(f"Erro no servidor: {response.text}")
            
            except Exception as e:
                status.update(label="❌ Erro de Conexão", state="error")
                st.error(f"O Backend está desligado? {e}")