# 🛡️ Enterprise AI Privacy Firewall (Sanitizador LGPD)

Este projeto foi desenvolvido para resolver um problema crítico no uso de IAs em ambientes corporativos: o risco de vazamento de dados sensíveis (PII) e o descumprimento da LGPD.

## 🚀 Como funciona?
O sistema atua como um "Cofre" entre o usuário e o LLM (Gemini). 
1. **Interceptação**: Captura o texto do usuário.
2. **Sanitização**: Identifica dados sensíveis (Nomes, CPFs, Telefones) usando NLP (Microsoft Presidio) e Regex customizados.
3. **Anonimização**: Substitui dados reais por tokens (ex: `[PERSON_1]`).
4. **Processamento Seguro**: Envia o texto anônimo para a IA.
5. **Restauração**: Reinsere os dados originais na resposta final antes de entregar ao usuário.

## 🛠️ Tecnologias Utilizadas
- **Python 3.x**
- **FastAPI**: Backend de alta performance.
- **Streamlit**: Interface frontend moderna e intuitiva.
- **Microsoft Presidio**: Mecanismo de detecção de PII.
- **LangChain & Google Gemini**: Integração com Inteligência Artificial.

## 🔧 Como Executar
1. Clone o repositório.
2. Crie um ambiente virtual: `python -m venv venv`.
3. Instale as dependências: `pip install -r requirements.txt`.
4. Configure sua `GOOGLE_API_KEY` no arquivo `.env`.
5. Execute o script `ligar_tudo.bat` (Windows).