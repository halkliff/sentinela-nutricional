# Sentinela Nutricional 🛡️

### Vigilância Epidemiológica de Insegurança Alimentar Infantil via Hemogramas

![Python 3.12](https://img.shields.io/badge/Python-3.12-blue?style=flat&logo=python)
![Flask](https://img.shields.io/badge/Framework-Flask-green?style=flat&logo=flask)
![Docker](https://img.shields.io/badge/Deploy-Docker-2496ED?style=flat&logo=docker)
![Status](https://img.shields.io/badge/Status-MVP-orange)

> **Projeto de Engenharia de Software Aumentada** <br>
> *Uma solução de saúde pública desenvolvida com auxílio de IA Generativa para detectar "Fome Oculta" em populações vulneráveis.*

![app screen](/app-screen.png)

## 📋 Sobre o Projeto

O **Sentinela Nutricional** é um sistema de inteligência geográfica que analisa dados laboratoriais (hemogramas) para identificar padrões de **Anemia Ferropriva** em crianças de 6 meses a 12 anos.

Diferente de sistemas de gestão hospitalar comuns, este projeto utiliza exames de rotina como *proxy* (indicador indireto) para mapear **Desertos Alimentares** e **Insegurança Nutricional** em tempo real, permitindo que gestores públicos atuem com precisão cirúrgica em comunidades carentes.

### [💡 A Lógica Médica (O Algoritmo)](/README_GESTOR.md)

Baseado na análise clínica (Hemograma Completo), o sistema aplica um algoritmo de "Dupla Checagem" ajustado por tabelas de referência pediátricas da OMS:

1. **Checagem 1 (Hemoglobina):** Identifica a anemia.
2. **Checagem 2 (VCM - Volume Corpuscular Médio):** Identifica a microcitose (células pequenas).
3. **Resultado:** Se `Anemia` + `Microcitose` = **Alto Risco de Carência de Ferro (Fome)**.

---

## 🏗️ Arquitetura e Design

O sistema foi projetado com uma arquitetura modular, separando a lógica de domínio médico da camada de apresentação web.

### Diagrama de Componentes

![components](/images/diagrama-arquitetura-componentes.png)

### Diagrama de Sequência

![sequence](/images/diagrama-sequencia-inicial-dados-hematologicos.png)

---

## [🛠️ Ferramentas e Técnicas Utilizadas](/ferramentas.md)

Este projeto foi desenvolvido sob o paradigma da Engenharia de Software Aumentada, onde a inteligência humana define a estratégia e valida a qualidade, enquanto Modelos de Linguagem (LLMs) aceleram a execução e oferecem suporte técnico multidisciplinar.

---

## [📚 Documentação de Requisitos](/user-stories.md)

Neste documento, detalham-se os requisitos do sistema de previsão hematológica, organizado em épicos e histórias de usuário.
