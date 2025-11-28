import pytest
from sentinela_nutricional import NutritionalSentinel

# ==============================================================================
# SUÍTE DE TESTES: Garantia da Lógica Médica (Dr. Ana Laura Rules)
# ==============================================================================

class TestNutritionalSentinel:

    # CASO 1: A Criança Saudável (Caminho Feliz)
    def test_child_normal(self):
        # Criança de 3 anos (36 meses), Hb 12 (Ok), VCM 80 (Ok)
        result = NutritionalSentinel.analyze_patient(age=36, hb=12.0, vcm=80.0)
        assert result == "NORMAL"

    # CASO 2: O Alvo do Projeto (Fome/Ferro)
    def test_iron_deficiency_alert(self):
        # Lactente de 1 ano (12 meses).
        # Tabela diz: Hb min 11.0, VCM min 70.0
        # Paciente tem: Hb 10.0 (Baixo) e VCM 65.0 (Baixo - Microcitose)
        result = NutritionalSentinel.analyze_patient(age=12, hb=10.0, vcm=65.0)
        assert result == "RISCO_ALTO_FERROPRIVA"

    # CASO 3: Anemia de outra causa (Ex: B12 ou Genética)
    def test_anemia_without_microcytosis(self):
        # Criança anêmica, mas com célula de tamanho normal
        result = NutritionalSentinel.analyze_patient(age=12, hb=10.0, vcm=80.0)
        assert result == "ANEMIA_INVESTIGAR" # Não deve marcar como Fome/Ferropriva

    # CASO 4: Fronteira de Idade (Boundary Testing)
    def test_age_boundaries(self):
        # Bebê de 5 meses (Fora do escopo, pois referência começa em 6)
        assert NutritionalSentinel.analyze_patient(age=5, hb=10.0, vcm=70.0) == "FORA_DO_ESCOPO"

        # Adolescente de 145 meses (12 anos e 1 mês - Fora do escopo)
        assert NutritionalSentinel.analyze_patient(age=145, hb=10.0, vcm=70.0) == "FORA_DO_ESCOPO"

    # CASO 5: O "Falso Doente" (A lógica adulta aplicada à criança)
    def test_false_positive_prevention(self):
        # Um adulto com VCM 72 é doente. Um bebê de 8 meses com VCM 72 é SAUDÁVEL.
        # O sistema DEVE saber a diferença.
        result = NutritionalSentinel.analyze_patient(age=8, hb=11.5, vcm=72.0)
        assert result == "NORMAL"