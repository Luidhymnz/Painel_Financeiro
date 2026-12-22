
from fastapi import APIRouter

router = APIRouter()


@router.get("/despesas")
def listar_despesas():
    return "Lista de despesas cadastradas!"


@router.get("/despesas/{id}")
def buscar_despesa(id: int):
    return f"Despesa com ID {id}!"


@router.post("/despesas")
def criar_despesa():
    return "Despesa criada com sucesso!"


@router.put("/despesas/{id}")
def atualizar_despesa(id: int):
    return f"Despesa com ID {id} atualizada com sucesso!"


@router.delete("/despesas/{id}")
def deletar_despesa(id: int):
    return f"Despesa com ID {id} deletada com sucesso!"
