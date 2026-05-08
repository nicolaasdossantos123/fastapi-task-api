from fastapi import APIRouter
from models import Tarefa
from database import cursor, conexao

router = APIRouter()

@router.post("/tarefas")
def inserir_tarefa(tarefa: Tarefa):
    cursor.execute(
        "INSERT INTO tarefas (nome, concluida) VALUES (?, ?)",
        (tarefa.nome, tarefa.concluida)
    )
    conexao.commit()

    id_gerado = cursor.lastrowid

    return {
        "mensagem": "Tarefa adicionada!",
        "id": id_gerado,
        "nome": tarefa.nome,
        "concluida": tarefa.concluida
    }


@router.get("/tarefas")
def listar_tarefas(nome=None, concluida_id=None, limit: int=5, offset: int=0):
    
    resultado = []
    parametros = []
    
    query = "SELECT * FROM tarefas WHERE 1=1"
    
        
    if nome:
            query += " AND nome LIKE ?"
            parametros.append(f"%{nome}%")

            
    if concluida_id is not None:
        query += " AND concluida = ?"
        parametros.append(concluida_id)
            
    query += " LIMIT ? OFFSET ?" 
           
    parametros.append(limit)
    parametros.append(offset)
            
    cursor.execute(query, parametros)       
        
    
    dados = cursor.fetchall()
    
    for t in dados:
        lista = {
            "id": t[0],
            "nome": t[1],
            "concluida": bool(t[2])
        }
    
        resultado.append(lista)
    
    return {
        "total": len(resultado),
        "limit": limit,
        "offset": offset,
        "dados": resultado
    }
    


@router.put("/tarefas/{id}")
def atualizar_tarefa(id: int, dados: Tarefa):
    cursor.execute(
        "UPDATE tarefas SET nome = ?, concluida = ? WHERE id = ?",
        (dados.nome, dados.concluida, id)
    )
    conexao.commit()

    if cursor.rowcount == 0:
        return {"erro": "Tarefa não encontrada"}

    return {"mensagem": "Tarefa atualizada"}


@router.delete("/tarefas/{id}")
def deletar_tarefa(id: int):
    cursor.execute(
        "DELETE FROM tarefas WHERE id = ?",
        (id,)
    )
    conexao.commit()

    if cursor.rowcount == 0:
        return {"erro": "Tarefa não encontrada"}

    return {"mensagem": "Tarefa deletada"}


@router.delete("/tarefas")
def limpar_tarefas():
    cursor.execute("DELETE FROM tarefas")
    cursor.execute("DELETE FROM sqlite_sequence WHERE name='tarefas'")
    conexao.commit()

    return {"mensagem": "Todas as tarefas foram removidas"}

@router.get("/tarefas/{id}")
def buscar_id(id: int):
    cursor.execute(
        "SELECT * FROM tarefas WHERE id = ?",
        (id,)
    )
    
    dados = cursor.fetchone()
    
    if dados is None:
        return {"erro": "Tarefa não encontrada"}
    
    return {
        "id": dados[0],
        "nome": dados[1],
        "concluida": bool(dados[2])
    }
    
    