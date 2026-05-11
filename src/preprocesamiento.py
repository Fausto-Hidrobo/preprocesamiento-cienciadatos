import pandas as pd


def cargar_datos(ruta):
    return pd.read_csv(ruta)


def eliminar_nulos(df):
    return df.dropna()


def eliminar_duplicados(df):
    return df.drop_duplicates()


def normalizar_texto(df, columna):
    df[columna] = df[columna].str.lower().str.strip()
    return df


def mostrar_info(df):
    print(df.info())
    print(df.head())
