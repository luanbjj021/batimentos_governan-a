import pandas as pd


def limpar_login(email):
    if pd.isna(email):
        return None

    email = email.lower().strip()

    if "@" in email:
        email = email.split("@")[0]

    if email.endswith(".ext") or email.endswith(".fxt"):
        email = email.rsplit(".", 1)[0]

    return email


def padronizar_colunas(df):
    df.columns = (
        df.columns
        .str.lower()
        .str.strip()
        .str.replace(" ", "_")
    )
    return df
