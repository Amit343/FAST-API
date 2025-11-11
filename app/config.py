# In config.py
DB_USER = "neondb_owner"
DB_PASSWORD = "npg_AIYHbley6Jv1"
DB_HOST = "ep-sweet-dust-a194kfcz-pooler.ap-southeast-1.aws.neon.tech"
DB_PORT = "5432"
DB_NAME = "Amit DB"  # Note the space here—no %20!

DATABASE_URL = (
    f"postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/"
    f"{DB_NAME}?sslmode=require&channel_binding=require"
)