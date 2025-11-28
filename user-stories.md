# 📋 Product Backlog: Sistema de Previsão Hematológica

Este documento detalha os requisitos do sistema de previsão hematológica, organizado em épicos e histórias de usuário.

## Visão Geral

O sistema visa processar grandes volumes de dados de exames laboratoriais, garantindo conformidade com a LGPD, e fornecer previsões precisas sobre condições hematológicas. As funcionalidades são divididas em épicos que abrangem desde a ingestão de dados até a geração de relatórios.

## Épico 1: Ingestão e Segurança (A Base)

Sem isso, não há dados para processar e o sistema é ilegal.

### US01 - Anonimização e Ingestão em Lote

> **Como** Engenheiro de Dados (ou Compliance Officer), **Quero** que o sistema receba os arquivos HL7 FHIR brutos e remova automaticamente os identificadores diretos (Nome, CPF) antes de qualquer análise, Para que possamos processar 65.000 exames/dia em conformidade com a LGPD e sem risco de vazamento de dados sensíveis.

#### Critérios de Aceitação

* O script deve rodar em modo batch (agendado) e não em tempo real.
* Deve gerar um hash único para o paciente (para permitir histórico anônimo).
* Campos removidos: Nome, CPF, Endereço, Telefone.
* Campos mantidos: Idade, Sexo, CEP (apenas 3 primeiros dígitos para região) e dados clínicos.

![diagrama sequencia](/images/diagrama-sequencia-inicial-dados-hematologicos.png)

## Épico 2: Filtragem e Higienização Pediátrica

_O desafio aqui é limpar os dados para focar apenas no público-alvo._

### US02 - O Filtro Pediátrico

> **Como** Analista de Dados, **Quero** processar apenas os registros de pacientes com idade entre 6 meses e 12 anos, excluindo neonatos (regras diferentes) e adultos, Para que o mapa reflita exclusivamente a realidade da nutrição infantil.

#### Critério de Aceitação

* Input: Arquivo bruto com todas as idades.
* Processamento: Descartar registros onde `Idade > 12 anos`.
* Output: Dataset limpo "População Infantil".

## Épico 3: O Algoritmo "Sentinela da Fome"

_Aqui aplicamos a lógica do vídeo focada em VCM e Hb._

### US03 - Detecção de Anemia Ferropriva (O Marcador de Fome)

> **Como** Nutricionista de Saúde Pública, **Quero** identificar automaticamente crianças com perfil de anemia microcítica (Hemoglobina Baixa E VCM Baixo), Para que possamos diferenciar desnutrição (falta de ferro) de outras causas.

#### Critério de Aceitação (Complexidade "Aumentada")

* O sistema deve aplicar tabelas de referência dinâmicas (ex: anemia em criança de 1 ano é diferente de 10 anos).
* Regra de Ouro: Se `Hb < Limite_Idade` E `VCM < 80` (ajustado) -> Classificar como **"Risco Nutricional Alto"**.

## Épico 3: Visualização Geoespacial

### US04 - O Mapa de Calor da Insegurança Alimentar

> **Como** Gestor de Políticas Públicas, **Quero** visualizar um mapa onde as cores representam a densidade de casos de anemia ferropriva por bairro ou comunidade, Para que eu possa enviar caminhões de assistência ou suplementação para os locais exatos ("Áreas Quentes").

#### Critério de Aceitação

* Agrupar casos positivos (US03) por CEP ou coordenadas.
* Visualização: Áreas vermelhas não indicam "muitas pessoas", indicam "alta porcentagem de crianças anêmicas naquele local".
* Interface deve permitir zoom para nível de rua/bairro.
