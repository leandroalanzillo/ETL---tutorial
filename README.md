# Do JSON ao CSV: Construindo um Pipeline ETL com Python

> Pipeline ETL completo integrando a API DummyJSON — extraindo, transformando e carregando dados de forma automatizada com Python.

---

## 📌 Sobre o Projeto

Este projeto tem como objetivo demonstrar na prática as etapas de um pipeline ETL (Extract, Transform, Load) utilizando Python, consumindo dados da API pública DummyJSON e organizando-os em camadas de dados seguindo princípios da Arquitetura Medallion.

Projeto inspirado no canal: [Data Engineer Help](https://www.youtube.com/@DataEngineerHelp)

---

## 🔧 Tecnologias Utilizadas

- Python 3.14
- [requests](https://pypi.org/project/requests/) — requisições HTTP
- [json](https://docs.python.org/3/library/json.html) — manipulação de dados JSON
- [pandas](https://pandas.pydata.org/) — transformação e exportação de dados

---

## 📐 Arquitetura do Pipeline

```
API DummyJSON
      ↓
  [ Extract ]
      ↓
  raw/ (JSON)        ← dados brutos
      ↓
  [ Transform ]
      ↓
  curated/ (CSV)     ← dados prontos para análise
```

---

## 🗂️ Estrutura de Pastas

```
ETL-tutorial/
├── raw/
│   ├── users/         # JSONs brutos de usuários
│   └── products/      # JSONs brutos de produtos
├── curated/
│   ├── users/         # CSVs transformados de usuários
│   └── products/      # CSVs transformados de produtos
├── ETL.py             # Script principal
├── .gitignore
└── README.md
```

---

## 🚀 Como Executar

**1. Clone o repositório**
```bash
git clone https://github.com/seu-usuario/ETL---tutorial.git
cd ETL---tutorial
```

**2. Instale as dependências**
```bash
pip install requests pandas
```

**3. Crie as pastas necessárias**
```bash
mkdir -p raw/users raw/products curated/users curated/products
```

**4. Execute o script**
```bash
python ETL.py
```

---

## 📋 Etapas do ETL

### Extract — Extração
Requisições HTTP do tipo GET são feitas aos endpoints da API DummyJSON, coletando os dados de usuários e produtos em formato JSON, que são salvos na camada `raw/`.

**Endpoints utilizados:**
- Usuários: `https://dummyjson.com/users/{id}`
- Produtos: `https://dummyjson.com/products/{id}`

### Transform — Transformação
Os arquivos JSON brutos são lidos da camada `raw/`, convertidos em DataFrame com `pd.json_normalize()` — que achata campos aninhados automaticamente — e exportados como CSV para a camada `curated/`.

### Load — Carregamento
Os dados são organizados em duas camadas:

| Camada | Pasta | Formato | Descrição |
|---|---|---|---|
| Raw | `raw/` | JSON | Dados brutos da API |
| Curated | `curated/` | CSV | Dados prontos para análise |

---

## 📊 Dados Extraídos

| Endpoint | Registros | Campos |
|---|---|---|
| users | 10 | id, nome, email, endereço, etc. |
| products | 10 | id, título, preço, categoria, etc. |

---

## 💡 Conceitos Aplicados

- Consumo de APIs REST
- Manipulação de dados com Python
- Estruturação de pipelines de dados
- Boas práticas em Engenharia de Dados
- Arquitetura de camadas de dados (Medallion)
- Versionamento com Git e GitHub

---

## 👤 Autor

**Leandro Aciole Lanzillo**

[![LinkedIn](https://img.shields.io/badge/LinkedIn-0077B5?style=flat&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/seu-perfil)
[![GitHub](https://img.shields.io/badge/GitHub-100000?style=flat&logo=github&logoColor=white)](https://github.com/seu-usuario)
