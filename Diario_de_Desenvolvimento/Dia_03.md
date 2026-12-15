# Diário de Desenvolvimento — Dia 03

**Projeto:** Painel Financeiro  
**Data:** 15/12/2026  
**Etapa:** FastAPI — Rotas, endpoints e introdução à modularização.

## 1. Conteúdos estudados

Hoje avancei nos fundamentos de desenvolvimento de APIs utilizando FastAPI.

### Rotas e endpoints

Aprendi que:
- Uma rota representa um caminho disponibilizado pela aplicação.
- Um endpoint combina um caminho com um método HTTP.
- Uma função é responsável por executar a operação associada à rota.
- O `return` devolve o resultado da função.

### Métodos HTTP

Estudei e pratiquei os quatro métodos:

| Método | Finalidade |
|---|---|
| GET | Consultar informações |
| POST | Criar informações |
| PUT | Atualizar informações |
| DELETE | Excluir informações |

### Criação de endpoints

Implementei no `main.py`:

- GET `/inicio`
- GET `/receita`
- POST `/receita`
- PUT `/receita`
- DELETE `/receita`

As rotas foram registradas e apareceram corretamente na documentação automática do FastAPI.

**Observação:** neste momento, as operações retornam mensagens de confirmação. Ainda não realizam operações reais no banco de dados.

## 2. Execução da aplicação

Consegui executar novamente o servidor utilizando:

```powershell
python -m uvicorn backend.main:app --reload
```

Também acessei a documentação automática:

```text
http://127.0.0.1:8000/docs
```

Conferi os endpoints disponíveis no Swagger UI.

## 3. Introdução à modularização Python

Comecei a estudar como organizar projetos com vários arquivos e pastas.

Aprendi que:

- Um arquivo `.py` pode funcionar como um módulo.
- `import` permite utilizar funcionalidades de outros módulos.
- `from ... import ...` permite importar uma definição específica.
- É recomendado organizar as importações no início do arquivo.

Também conheci a ideia de separar responsabilidades entre arquivos, evitando concentrar todo o código no `main.py`.

**Ainda preciso praticar a comunicação entre arquivos Python.**

## 4. Aprendizados do dia

- Criação de rotas GET, POST, PUT e DELETE.
- Diferença entre rota e endpoint.
- Relação entre decoradores, funções e retornos.
- Execução do servidor Uvicorn.
- Utilização do Swagger UI.
- Introdução aos módulos e imports em Python.

## 5. Próxima etapa

**Aula 04 — Modularização em Python**

Próximos objetivos:

1. Criar arquivos Python separados.
2. Importar funções e variáveis.
3. Fazer arquivos conversarem entre si.
4. Organizar as rotas do Painel Financeiro.
5. Conhecer `APIRouter()` e `include_router()`.

---

**Status:** Etapa de fundamentos de endpoints concluída. Próxima etapa: organização modular do projeto.
