
from pathlib import Path

import boto3
import pandas as pd


def build_key(cod_serie: int, ano: int, mes: int) -> str:
    return (
        f"raw/sgs/serie={cod_serie}/ano={ano}/mes={mes:02d}/"
        f"sgs_{cod_serie}_{ano}_{mes:02d}.parquet"
    )


def save_parquet(df: pd.DataFrame, local_path: Path) -> Path:
    local_path.parent.mkdir(parents=True, exist_ok=True)
    df.to_parquet(local_path, index=False)
    return local_path


def upload_to_s3(local_path: Path, bucket: str, key: str) -> None:
    s3 = boto3.client("s3")
    s3.upload_file(str(local_path), bucket, key)