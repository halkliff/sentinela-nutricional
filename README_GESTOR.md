# 🛡️ Sentinela Nutricional: Guia de Interpretação

## O que é este sistema?

Uma ferramenta de inteligência geográfica que processa hemogramas infantis para identificar fome oculta (Anemia Ferropriva) em tempo real.

## Como ler o Mapa de Calor?

O mapa utiliza um algoritmo de dupla checagem (Hemoglobina + VCM) ajustado para idade pediátrica.

* **🟢 Verde (Baixo Risco)**: Regiões onde a prevalência de anemia ferropriva é < 10%. Acompanhamento de rotina.

* **🟠 Laranja (Alerta)**: Prevalência entre 10% e 25%. Indica necessidade de campanhas de suplementação de ferro nas escolas locais.

* **🔴 Vermelho (Crítico - "Área Quente")**: Prevalência > 25%. Ação Imediata Necessária:
  * Investigação de segurança alimentar no bairro.

  * Envio de equipes de saúde da família.

  * Distribuição de suplementos emergenciais.

## Limitações Técnicas

* O sistema filtra automaticamente pacientes fora da faixa etária (6 meses a 12 anos).

* Casos de anemia genética (ex: Talassemia) são segregados para não distorcer os dados de nutrição.
