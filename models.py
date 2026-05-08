from pydantic import BaseModel

class Tarefa(BaseModel):
    nome: str
    concluida: bool = False