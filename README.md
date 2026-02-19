# 🔎 Batimento de Governança de Acessos

## 📌 Objetivo

Automatizar a reconciliação de acessos entre uma base de identidade (IDM) e uma base de aplicação (APP), identificando divergências e conformidades de forma estruturada e auditável.

---

## 🧠 Problema de Negócio

Processos manuais de comparação de acessos:

- São suscetíveis a erro
- Não escalam
- Não geram rastreabilidade adequada
- Demandam alto esforço operacional

Este projeto transforma o processo em um pipeline automatizado utilizando Python.

---

## 🏗️ Arquitetura

batimentos_governanca/
│
├── README.md
├── input/ (aqui vão seus arquivos .xlsx ou .csv)
├── output/
├── scripts/
│ ├── main.py
│ ├── config.py
│ ├── transformacao.py
│ └── reconciliacao.py


---

## ⚙️ Fluxo do Pipeline

1. Leitura das bases (Excel e CSV)
2. Padronização de colunas
3. Limpeza de login a partir do e-mail
4. Geração de chave composta: login + perfil + base
5. Merge com `how="outer"` e `indicator=True`
6. Classificação:
- Divergências
- Conformes
7. Geração de:
- Relatório Excel
- Resumo executivo (.txt)

---

## 📊 Regras de Classificação

### 🔴 Divergência
- Registro apenas no IDM
- Registro apenas na APP
- Perfil diferente
- Base diferente
- Login diferente

### 🟢 Conforme
- Existe nas duas bases
- Perfil igual
- Base igual
- Login igual

---
🛠 Tecnologias

Python

Pandas

Estrutura modular

ExcelWriter

📈 Possíveis Evoluções

Integração com banco de dados

Logs estruturados

Interface web

Agendamento automático

Dashboard Power BI

🎯 Benefícios

Redução de risco operacional

Padronização de governança

Evidência auditável

Processo escalável

## 🚀 Como Executar

Na raiz do projeto:

```bash
python scripts/main.py


para instalar Instalar dependências:

pip install pandas openpyxl.



