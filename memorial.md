# 📂 Memorial Descritivo

![mindmap](/images/mindmap-sentinela-nutricional.png)

Aqui estão os pontos de destaque do projeto, conectando o mapa acima com as ações reais que tomamos.

## 1. Fase de Descoberta: O Poder da Síntese Multimodal

* **O Desafio**: Unir um requisitos descritos em reuniões / vídeos técnicos de medicina com um edital governamental.
* **A Técnica "Aumentada"**: Usamos a IA para extrair a lógica clínica e aplicá-la a um problema social.
* **O *"Pulo do Gato"* (Insight)**: A decisão estratégica de mudar o escopo. Ao invés de apenas prever filas de hospital, decidimos usar os dados para combater a **Insegurança Alimentar Infantil**. Isso demonstra que o Engenheiro Aumentado não apenas cria códigos, mas propõe valor.

## 2. Fase de Design: Documentação Viva

* **Ferramenta**: Mermaid *(via IA)*.
* **Evidência**:
  * *Diagrama de Sequência*: Mostrou o processamento em lote (Batch) na madrugada.
  * *Diagrama de Componentes*: Definiu claramente a separação entre **Application Core** (`Flask`) e **Domain Logic** (`Regras Médicas`).
* **Lição**: A IA gera diagramas mais rápido que arrastar caixas no Visio, permitindo iterações rápidas de arquitetura.

## 3. Fase de Construção: Código Moderno e Seguro

* **Restrição Técnica**: Exigência de Python 3.12+ e Tipagem Estática.
* **O Código**:
  * Uso de `@dataclass` para estruturar as tabelas de referência da OMS.
  * Uso de type hints como `Literal` e `Optional` para garantir que o compilador/IDE pegue erros antes da execução.
* **Algoritmo Sentinela**: A implementação da lógica `if anemia AND microcitose -> FOME`. Isso traduziu biologia para `if/else`.

## 4. Fase de Entrega: Confiança e Robustez

* **Testes (Pytest)**: Criamos casos de teste específicos para evitar "falsos positivos" (não confundir um bebê saudável com um adulto anêmico).

* **Docker**: O Dockerfile criado garante que o sistema rode em qualquer nuvem ou servidor local do governo sem conflito de dependências.

## 5. Metacognição: Técnicas de Prompt Utilizadas

Aqui está uma lista de técnicas que usamos para obter esses resultados:

* **Persona**: "Atue como um Médico Regulador", "Atue como Arquiteto de Software".

* **Chain of Thought (Cadeia de Pensamento)**: "Primeiro defina a lógica, depois o código, depois os testes".

* **Constraints (Restrições)**: "Use Python 3.12", "Use Tipagem Estática", "Gere saída em Mermaid".
