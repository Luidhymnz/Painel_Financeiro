from fastapi import FastAPI
from backend.router import receitas, despesas 

app = FastAPI(
    title="Painel Financeiro",
    description="API para gerenciamento de finanças pessoais.",
    version="0.1.0"
)


app.include_router(receitas.router)
app.include_router(despesas.router)



@app.get("/inicio")
def inicio():
    return "Bem vindo ao meu painel Financeiro!"