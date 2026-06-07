

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-bce348a1e1a14e34bf8da748db660e1b-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3ODA4MTY1NDUsInAiOnsicm9hIjp7Im5zIjpbIjAxOWVhMGVmLWZlMDEtNzlkZS1hOTViLTk2YTQ5NjQyODk5ZSJdfSwicnciOnsibnMiOlsiMDE5ZWEwZWYtZmUwMS03OWRlLWE5NWItOTZhNDk2NDI4OTllIl19fSwicmlkIjoiMjAwNzdiZTgtYmY0OS00YjIwLThiYjctNjk5ZGJkZWRhNzEzIn0.VITwNadHJCbMJMan_b7SqsNGhpYFLP1HVioIFgEsxBxo1F3NuPdHIxYsJO3PzInU2KRAFN-LKB-Bc_irep-yDg",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

