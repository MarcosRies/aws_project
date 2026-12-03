from datetime import date, timedelta
import requests
import pandas as pd


def month_range(ano: int, mes: int) -> tuple[date, date]:
    inicio = date(ano, mes, 1)

    if mes == 12:
        proximo = date(ano + 1, 1, 1)
    else:
        proximo = date(ano, mes + 1, 1)

    fim = proximo - timedelta(days=1)
    return inicio, fim


def fetch_series_sgs(cod_serie: int, ano: int, mes: int) -> list:
    inicio, fim = month_range(ano, mes)

    base_url = f"https://api.bcb.gov.br/dados/serie/bcdata.sgs.{cod_serie}/dados"
    parameters = {
        "formato": "json",
        "dataInicial": inicio.strftime("%d/%m/%Y"),
        "dataFinal": fim.strftime("%d/%m/%Y"),
    }

    response = requests.get(base_url, params=parameters, timeout=10)

    if response.status_code == 404 and "Value(s) not found" in response.text:
        return []

    response.raise_for_status()
    return response.json()

def to_dataframe(json_data: list) -> pd.DataFrame:

    if not json_data:
        return pd.DataFrame(json_data)

    df = pd.DataFrame(json_data)

    df["valor"] = pd.to_numeric(df["valor"])

    df["data"] = pd.to_datetime(df["data"], format="%d/%m/%Y")

    return df


dados = fetch_series_sgs(11,2026,1)
df = to_dataframe(dados)
print(df.dtypes)
print(df.head())

