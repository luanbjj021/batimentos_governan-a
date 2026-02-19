def gerar_chave(df):
    colunas_necessarias = ["login", "perfil", "base"]

    for col in colunas_necessarias:
        if col not in df.columns:
            raise ValueError(f"Coluna obrigatória ausente: {col}")

    df["chave"] = (
        df["login"].astype(str) + "_" +
        df["perfil"].astype(str) + "_" +
        df["base"].astype(str)
    )

    return df


def gerar_resumo(batimento):
    total = len(batimento)
    conformes = len(batimento[batimento["_merge"] == "both"])
    divergencias = len(batimento[batimento["_merge"] != "both"])

    resumo = f"""TOTAL DE REGISTROS: {total}
CONFORMES: {conformes}
DIVERGENCIAS: {divergencias}
"""

    return resumo

def classificar_batimento(df_merge):

    # Divergências:
    divergencias = df_merge[
        (df_merge["_merge"] != "both") |
        (df_merge["perfil_x"] != df_merge["perfil_y"]) |
        (df_merge["base_x"] != df_merge["base_y"]) |
        (df_merge["login_x"] != df_merge["login_y"])
    ]

    # Conformes:
    conformes = df_merge[
        (df_merge["_merge"] == "both") &
        (df_merge["perfil_x"] == df_merge["perfil_y"]) &
        (df_merge["base_x"] == df_merge["base_y"]) &
        (df_merge["login_x"] == df_merge["login_y"])
    ]

    return divergencias, conformes
