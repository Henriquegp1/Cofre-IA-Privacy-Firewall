from presidio_analyzer import AnalyzerEngine, PatternRecognizer, Pattern
from presidio_analyzer.nlp_engine import NlpEngineProvider

class DataSanitizer:
    def __init__(self):
        # 1. Configuração do Spacy
        configuration = {
            "nlp_engine_name": "spacy",
            "models": [{"lang_code": "pt", "model_name": "pt_core_news_lg"}]
        }
        provider = NlpEngineProvider(nlp_configuration=configuration)
        nlp_engine = provider.create_engine()

        # 2. Inicializa o motor
        self.analyzer = AnalyzerEngine(nlp_engine=nlp_engine, supported_languages=["pt"])
        
        # === RECONHECEDOR DE TELEFONE (Que já tínhamos) ===
        phone_pattern = Pattern(name="br_mobile_pattern", regex=r"\b(?:\d{2})?9\d{8}\b", score=0.6)
        br_phone_recognizer = PatternRecognizer(
            supported_entity="PHONE_NUMBER",
            patterns=[phone_pattern],
            supported_language="pt"
        )
        self.analyzer.registry.add_recognizer(br_phone_recognizer)

        # === NOVIDADE: RECONHECEDOR DE CPF "VISUAL" (Sem matemática) ===
        # Regex explica: 3 digitos + ponto opcional + 3 digitos + ponto opcional...
        # Isso pega: 111.222.333-44 E TAMBÉM 11122233344
        cpf_pattern = Pattern(name="br_cpf_visual", regex=r"\b\d{3}\.?\d{3}\.?\d{3}-?\d{2}\b", score=0.9)
        
        br_cpf_recognizer = PatternRecognizer(
            supported_entity="CPF_VISUAL", # Criamos uma etiqueta nova só pra garantir
            patterns=[cpf_pattern],
            supported_language="pt"
        )
        self.analyzer.registry.add_recognizer(br_cpf_recognizer)
        # ==============================================================

        self.mapping = {}

    def anonymize(self, text: str) -> str:
        # Mantemos o threshold em 0.4
        results = self.analyzer.analyze(text=text, entities=[], language="pt", score_threshold=0.4)
        
        if not results:
            return text

        results_sorted = sorted(results, key=lambda x: x.start, reverse=True)
        
        anonymized_text = text
        self.mapping.clear()
        counter = 1

        for result in results_sorted:
            original_value = text[result.start:result.end]
            
            # === LISTA DE IGNORADOS ===
            # Se o "dado sensível" for apenas a palavra "CPF", "RG" ou "CNPJ", ignoramos.
            # O segredo é o NÚMERO, não a palavra "CPF".
            palavras_comuns = ["CPF", "RG", "CNPJ", "cpf", "rg", "cnpj"]
            
            if original_value in palavras_comuns:
                continue # Pula para o próximo, não censura a palavra
            # ====================================

            entity_type = result.entity_type
            
            fake_tag = f"[{entity_type}_{counter}]"
            self.mapping[fake_tag] = original_value
            
            anonymized_text = anonymized_text[:result.start] + fake_tag + anonymized_text[result.end:]
            counter += 1

        return anonymized_text

    def deanonymize(self, text: str) -> str:
        restored_text = text
        for fake_tag, original_value in self.mapping.items():
            restored_text = restored_text.replace(fake_tag, original_value)
        return restored_text
    

