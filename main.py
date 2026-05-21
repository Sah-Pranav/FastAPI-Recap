from fastapi import FastAPI
from utils.db import Base, engine
from src.tasks.models import TaskModel

Base.metadata.create_all(bind=engine)

app = FastAPI(title="This is my Task Manager API", description="This API allows you to manage your tasks efficiently.", version="1.0.0")