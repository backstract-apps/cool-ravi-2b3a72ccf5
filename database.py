

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-bf16f8a376e74353afe38a12ee337b9a-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzUwMzIyMDMsInAiOnsicm9hIjp7Im5zIjpbIjAxOWQ0ODI5LWQ3MDEtN2NmYi04NmFlLTFhZjhhYmNkYjY2NCJdfSwicnciOnsibnMiOlsiMDE5ZDQ4MjktZDcwMS03Y2ZiLTg2YWUtMWFmOGFiY2RiNjY0Il19fSwicmlkIjoiODI4NzUyYTQtNWI4NS00ODdkLWJiOTktNWRjMGM5Mjk3ZTZlIn0.UOptgXqnYnDvecKadAzb16lLWaEmkwzl3b1zqWz1XAwgtXJEGMRHSbY4L7yxbebAIfNcvPsxK1NmGqGQrs0UDg",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

