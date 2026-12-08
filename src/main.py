from pathlib import Path

from src.extract import fetch_series_sgs, to_dataframe
from src.load import build_key, save_parquet, upload_to_s3

# Configuração: o único lugar onde esses valores aparecem
COD_SERIE = 11
ANO = 2026
MES = 1
BUCKET = "test-project-aws-passo2"  # trocar pelo nome do bucket da sua conta


def main():
    # 1. buscar na API
    dados = fetch_series_sgs(COD_SERIE, ANO, MES)

    # 2. JSON -> DataFrame
    df = to_dataframe(dados)

    # 3. montar a key do S3
    key = build_key(COD_SERIE, ANO, MES)

    # 4. gravar local, com o mesmo nome do arquivo da key
    local_path = Path("data") / Path(key).name
    save_parquet(df, local_path)

    # 5. enviar para o S3
    upload_to_s3(local_path, BUCKET, key)

    print(f"Enviado para s3://{BUCKET}/{key}")


if __name__ == "__main__":
    main()
