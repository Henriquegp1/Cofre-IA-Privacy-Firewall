from core.sanitizer import DataSanitizer
from core.ai_client import AIClient

class PrivacyFirewall:
    def __init__(self):
        self.sanitizer = DataSanitizer()
        self.ai_client = AIClient() # Agora contratamos o cérebro também!

    def process_text(self, text: str) -> dict:
        # 1. O Segurança mascara o texto
        anonymized_text = self.sanitizer.anonymize(text)
        
        # 2. O Cliente IA envia o texto MASCARADO para o Google
        # A IA vai ler "[PERSON_1]" e vai responder "Olá [PERSON_1]"
        ai_response = self.ai_client.generate_response(anonymized_text)
        
        # 3. O Segurança pega a resposta e restaura os dados
        final_text = self.sanitizer.deanonymize(ai_response)

        return {
            "1_texto_original": text,
            "2_cofre_gerado": self.sanitizer.mapping,
            "3_texto_enviado_para_ia": anonymized_text,
            "4_resposta_bruta_ia": ai_response,
            "5_texto_final_usuario": final_text
        }