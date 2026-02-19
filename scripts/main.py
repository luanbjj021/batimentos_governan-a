import os
import pandas as pd
from config import *
from transformacao import limpar_login, padronizar_colunas
from reconciliacao import gerar_chave, gerar_resumo, classificar_batimento

print("Estou rodando em:", os.getcwd())
print("Iniciando batimento de governança...")

# Leitura
idm = pd.read_excel(INPUT_PATH + ARQUIVO_IDM)
app = pd.read_csv(INPUT_PATH + ARQUIVO_APP)

# Validação básica
if idm.empty or app.empty:
    raise ValueError("Uma das bases está vazia.")

# Padronização
idm = padronizar_colunas(idm)
app = padronizar_colunas(app)

# Limpeza
idm["login"] = idm["email"].apply(limpar_login)
app["login"] = app["email"].apply(limpar_login)

# Chave
idm = gerar_chave(idm)
app = gerar_chave(app)

# Merge
batimento = idm.merge(
    app,
    on="chave",
    how="outer",
    indicator=True
)

# Classificação
divergencias, conformes = classificar_batimento(batimento)

# Classificação
divergencias, conformes = classificar_batimento(batimento)

with pd.ExcelWriter(OUTPUT_PATH + "relatorio_batimento.xlsx") as writer:
    divergencias.to_excel(writer, sheet_name="Divergencias", index=False)
    conformes.to_excel(writer, sheet_name="Conformes", index=False)


# Resumo
resumo = gerar_resumo(batimento)

with open(OUTPUT_PATH + ARQUIVO_RESUMO, "w") as f:
    f.write(resumo)

print("Batimento finalizado com sucesso.")
