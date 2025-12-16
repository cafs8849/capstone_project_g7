



** ESTRUTURA DO PROJETO**

Capstone Project/
│
├── 00 - Imports iniciais.py
├── 01 - Funções de cálculo de custo.py
├── 02 - ETL e carga dos dados.py
├── 03 - Feature Engineering para previsão.py
├── 04 - Modelo Prophet.py
├── 05 - Modelo XGBoost.py
├── 06 - Recomendação Simples.py
├── 07 - Exportando para usar numa API FastAPI.py
│
├── Arquitetura.MD
│
├── electricity_tariff.csv
├── ingredients.csv
├── overheads.csv
├── recipe_ingredients.csv
├── recipes.csv
└── sales.csv

# Capstone Project – Sistema de Previsão de Custos e Recomendação para Confeitaria

Este projeto foi desenvolvido como **Trabalho de Conclusão de Curso (TCC)** do **MBA em Engenharia de Dados** e tem como objetivo construir um **sistema completo de cálculo de custos, previsão de demanda e recomendação de produtos** para uma confeitaria.

A estrutura do projeto foi organizada em scripts independentes, cada um responsável por uma etapa específica do pipeline de dados, seguindo boas práticas de engenharia de dados e machine learning.

---

## 📌 Visão Geral do Pipeline

```
Dados brutos (CSV)
   ↓
ETL / Padronização
   ↓
Cálculo de custo por bolo
   ↓
Feature Engineering
   ↓
Modelos de previsão
   ↓
Recomendação de produtos
   ↓
Exportação para API / Dashboard
```

---

## 📁 Estrutura dos Arquivos e Responsabilidades

### `00 - Imports iniciais.py`

**Responsabilidade:** Centralizar todos os imports do projeto.

**O que faz:**

* Importa bibliotecas como pandas, numpy, matplotlib, seaborn, xgboost, etc.
* Evita duplicação de imports nos demais scripts.
* Facilita manutenção e padronização do ambiente.

**Papel no pipeline:** Base técnica do projeto (não executa lógica de negócio).

---

### `01 - Funções de cálculo de custo.py`

**Responsabilidade:** Implementar toda a lógica de cálculo de custo por bolo.

**O que faz:**

* Calcula custo de ingredientes
* Calcula custo de energia elétrica
* Calcula custo de mão de obra
* Rateia overheads
* Consolida o custo total unitário

**Entradas:**

* Dados de receitas
* Dados de ingredientes
* Tarifas elétricas
* Parâmetros operacionais (forno, rendimento)

**Saídas:**

* Custo unitário por bolo
* Custo detalhado por componente

**Papel no pipeline:** Coração do projeto, responsável pela precificação correta.

---

### `02 - ETL e carga dos dados.py`

**Responsabilidade:** Realizar a ingestão e preparação dos dados.

**O que faz:**

* Leitura dos arquivos CSV
* Padronização de colunas
* Conversão de tipos (datas, números)
* Junções básicas entre tabelas

**Entradas:**

* Arquivos CSV (sales, recipes, ingredients, etc.)

**Saídas:**

* DataFrames limpos e prontos para uso

**Papel no pipeline:** Camada de dados, garantindo qualidade e consistência.

---

### `03 - Feature Engineering para previsão.py`

**Responsabilidade:** Criar variáveis explicativas para os modelos de previsão.

**O que faz:**

* Cria features temporais (dia da semana, mês, ano)
* Cria médias móveis
* Cria lags (1, 7, 14, 30 dias)
* Identifica finais de semana

**Entradas:**

* Dados de vendas tratados (ETL)

**Saídas:**

* Dataset preparado para modelos de Machine Learning

**Papel no pipeline:** Ponte entre os dados brutos e os modelos preditivos.

---

### `04 - Modelo Prophet.py`

**Responsabilidade:** Implementar um modelo clássico de séries temporais.

**O que faz:**

* Treina o modelo Prophet
* Captura tendências e sazonalidade automaticamente
* Gera previsões futuras (7 a 30 dias)
* Produz visualizações de tendência

**Entradas:**

* Vendas agregadas por data

**Saídas:**

* Previsões futuras
* Gráficos de decomposição

**Papel no pipeline:** Modelo baseline de séries temporais.

⚠️ *Observação:* Este script é conceitual no ambiente Python 3.11, podendo ser substituído por outros modelos.

“Inicialmente foi considerado o modelo Prophet para previsão de demanda, por sua capacidade de capturar automaticamente tendências e sazonalidades. No entanto, em função de restrições de compatibilidade com o ambiente Python 3.11, optou-se pela utilização do modelo XGBoost, que apresentou maior flexibilidade, desempenho superior em séries temporais curtas e melhor integração com variáveis explicativas.”
---

### `05 - Modelo XGBoost.py`

**Responsabilidade:** Implementar modelo de Machine Learning supervisionado para previsão de demanda.

**O que faz:**

* Treina modelo XGBoost
* Utiliza features criadas no Feature Engineering
* Avalia métricas como MAE e RMSE
* Serializa o modelo para uso futuro

**Entradas:**

* Dataset com features temporais

**Saídas:**

* Previsões
* Métricas de desempenho
* Arquivo de modelo (`.pkl`)

**Papel no pipeline:** Modelo principal do projeto, robusto e escalável.

---

### `06 - Recomendação Simples.py`

**Responsabilidade:** Gerar recomendações de produtos.

**O que faz:**

* Identifica bolos mais vendidos (popularidade)
* Identifica bolos mais vendidos por mês (sazonalidade)
* Combina popularidade e sazonalidade

**Entradas:**

* Histórico de vendas

**Saídas:**

* Lista de bolos recomendados

**Papel no pipeline:** Camada de inteligência de negócio.

---

### `07 - Exportando para usar numa API FastAPI.py`

**Responsabilidade:** Preparar os artefatos para uso em produção.

**O que faz:**

* Salva modelos treinados
* Define funções de inferência
* Integra o projeto com FastAPI

**Entradas:**

* Modelos treinados

**Saídas:**

* Endpoints prontos para consumo via API

**Papel no pipeline:** Camada de serving, transformando o projeto em produto.

---

## 📄 Arquivos de Dados (CSV)

* `sales.csv` → Histórico de vendas
* `recipes.csv` → Informações produtivas das receitas
* `ingredients.csv` → Custos de ingredientes
* `electricity_tariff.csv` → Tarifas de energia elétrica
* `overheads.csv` → Custos fixos e indiretos

Esses arquivos representam a **fonte de dados do sistema**.

---

## 📘 Arquitetura.MD

Documento que descreve:

* Arquitetura do sistema
* Fluxo de dados
* Decisões técnicas

Pode ser utilizado diretamente no TCC e nos slides de apresentação.

## 📊 Dashboard Analítico

O projeto inclui um dashboard analítico desenvolvido em Python utilizando as bibliotecas **Seaborn** e **Matplotlib**, com o objetivo de analisar o desempenho financeiro dos produtos.

## 📊 Dashboard Analítico – Evolução Financeira

### Lucro diário
![Lucro diário](docs/lucro_diario.png)

### Lucro por semana
![Lucro semanal](docs/lucro_semanal.png)

### Lucro acumulado em 6 meses
![Lucro acumulado](docs/lucro_acumulado_6_meses.png)

### 🔹 Bolos mais vendidos
![Bolos mais vendidos](docs/top_bolos_vendidos.png)

### 🔹 Receita estimada por bolo
![Receita por bolo](docs/receita_por_bolo.png)

### 🔹 Custo estimado por bolo
![Custo por bolo](docs/custo_por_bolo.png)

### 🔹 Lucro estimado por bolo
![Lucro por bolo](docs/lucro_por_bolo.png)


## ✅ Conclusão

O projeto foi estruturado de forma modular, com cada script representando uma etapa clara do pipeline de dados. Essa abordagem facilita manutenção, escalabilidade e entendimento do sistema, além de refletir boas práticas de Engenharia de Dados e Machine Learning aplicadas a um problema real de negócio.
