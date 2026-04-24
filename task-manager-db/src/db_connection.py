import os
import psycopg
from psycopg import OperationalError

DB_HOST     = os.getenv("DB_HOST",     "localhost")
DB_PORT     = os.getenv("DB_PORT",     "5432")
DB_NAME     = os.getenv("DB_NAME",     "task_manager")
DB_USER     = os.getenv("DB_USER",     "postgres")
DB_PASSWORD = os.getenv("DB_PASSWORD", "")


def get_connection():
    try:
        conn = psycopg.connect(
            host=DB_HOST,
            port=int(DB_PORT),
            dbname=DB_NAME,
            user=DB_USER,
            password=DB_PASSWORD or None,
            autocommit=False,
        )
        return conn
    except OperationalError as e:
        print(f"\n[ERRO] Nao foi possivel conectar ao banco de dados:\n{e}")
        raise
