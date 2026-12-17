from fastapi import APIRouter

router=APIRouter()

@router.get("/receita")
def receita():
    return "Lista de receita!"

@router.post("/receita")
def criar_receita():
    return "Receita criada com sucesso!"

@router.put("/receita")
def atualizar_receita():
    return "Receita atualizada com sucesso!"

@router.delete("/receita")
def deletar_receita():
    return "Receita deletada com sucesso!"