# 🛠️ Ferramentas e Técnicas Utilizadas

Este projeto foi desenvolvido sob o paradigma da Engenharia de Software Aumentada, onde a inteligência humana define a estratégia e valida a qualidade, enquanto Modelos de Linguagem (LLMs) aceleram a execução e oferecem suporte técnico multidisciplinar. Abaixo detalham-se os recursos empregados:

## 1. Stack Tecnológico (Implementação)

A escolha das tecnologias priorizou robustez, legibilidade e facilidade de implantação em ambientes governamentais com recursos limitados.

* **Linguagem**: **Python 3.12+**. Escolhida pela sua tipagem estática moderna e vasto ecossistema de ciência de dados.
* **Web Framework**: **Flask**. Utilizado para criar uma interface leve e funcional, seguindo o padrão MVC (Model-View-Controller) simplificado.
* **Processamento de Dados**: **Pandas** e **NumPy**. Empregados para a manipulação eficiente de vetores e dataframes, simulando o processamento de lotes de exames médicos.
* **Visualização Geoespacial**: **Folium**. Biblioteca utilizada para renderizar mapas interativos baseados em Leaflet.js, permitindo a visualização de "zonas quentes" de risco nutricional.
* **Infraestrutura**: **Docker**. Criação de containers para garantir a reprodutibilidade do ambiente e facilitar o deploy (princípio de "Write Once, Run Anywhere").

## 2. Práticas de Engenharia de Software

O código não foi apenas "gerado", foi arquitetado seguindo princípios de Clean Code e segurança.

* **Tipagem Estática Rigorosa (Type Hinting)**: Uso extensivo de anotações de tipo do Python (ex: `-> pd.DataFrame`, `List[Dict]`) para garantir clareza no fluxo de dados e prevenir erros de execução.
* **Dataclasses**: Utilização de estruturas de dados imutáveis para definir as regras de negócio (Tabelas de Referência OMS), aumentando a segurança semântica do código.
* **Separação de Responsabilidades**: Isolamento total da lógica de domínio (classe `NutritionalSentinel`) da camada de apresentação (rotas do Flask), facilitando testes e manutenção.
* **Testes Unitários (Pytest)**: Implementação de uma suíte de testes focada em "casos de borda" (ex: transição de faixas etárias) e prevenção de falsos positivos/negativos médicos.

## 3. Técnicas de Engenharia de Prompt (Interação com IA)

A eficácia do desenvolvimento deve-se ao uso estratégico de padrões de prompt para guiar o LLM:

* **Persona Adoption (Adoção de Persona)**: O LLM foi instruído a atuar alternadamente como *Médico Hematologista* (para regras de negócio), *Arquiteto de Software* (para UML) e *Engenheiro de Dados* (para pipelines), garantindo vocabulário e expertise adequados a cada fase.
* **Multimodal Context Injection**: Ingestão simultânea de dados não estruturados (transcrição de vídeo técnico) e estruturados (requisitos de texto) para síntese de regras de negócio complexas.
* **Chain of Thought (Cadeia de Pensamento)**: Decomposição de problemas complexos em etapas lógicas (ex: "Primeiro entenda a biologia, depois crie a tabela de dados, depois escreva o código").
Hard Constraints (Restrições Rígidas): Uso de comandos explícitos para limitar a criatividade da IA em favor da precisão técnica (ex: "Use APENAS Python 3.12", "Siga a sintaxe Mermaid").

## 4. Estratégia e Design

* **Pivotagem Estratégica (Human-in-the-Loop)**: O papel humano foi decisivo ao redirecionar o escopo inicial (gestão hospitalar genérica) para um problema de alto impacto social (insegurança alimentar/fome oculta), demonstrando que a IA é uma ferramenta de potência, mas a direção é humana.
* **Modelagem Visual (Mermaid)**: Uso de diagramas de Sequência e de Componentes para validar a arquitetura antes da escrita de qualquer linha de código.
