## 📅 Diário de Desenvolvimento — 22/12/2026

### 🎯 Objetivo do dia

Finalizar a estrutura inicial de rotas do backend, aplicar conceitos de modularização e atualizar o repositório do projeto no GitHub.

### 💻 Atividades realizadas

- Desenvolvimento dos endpoints de despesas utilizando os métodos HTTP `GET`, `POST`, `PUT` e `DELETE`.
- Utilização de parâmetros dinâmicos (`id`) nas rotas.
- Organização dos endpoints em módulos independentes de receitas e despesas.
- Implementação do `APIRouter` para modularização do backend.
- Integração dos módulos ao `main.py` através do `include_router()`.
- Testes de integração utilizando o Swagger.
- Versionamento e atualização do repositório no GitHub pelo terminal.

### 📚 Conhecimentos adquiridos

- Modularização e separação de responsabilidades.
- Importação de módulos e pacotes em Python.
- Funcionamento do `APIRouter` e do `include_router()`.
- Interpretação de mensagens de erro e debugging.
- Identificação dos estados dos arquivos no Git.
- Sincronização entre repositórios locais e remotos.

### 🐛 Dificuldades encontradas e soluções

| Problema | Solução |
|---|---|
| `ModuleNotFoundError` | Correção do caminho de importação, incluindo o pacote `backend`. |
| Erro no `git add` | Correção da sintaxe do comando, adicionando o espaço antes do ponto. |
| Rejeição do `git push` | Sincronização do repositório utilizando `git pull --rebase origin main`. |
| Alterações não preparadas para commit | Utilização correta do `git add .`. |

### 🛠️ Tecnologias e ferramentas utilizadas

`Python` · `FastAPI` · `APIRouter` · `Swagger` · `Uvicorn` · `Git` · `GitHub` · `VS Code`

### 🧠 Reflexão sobre o aprendizado

Durante o desenvolvimento de hoje, consegui compreender melhor a importância da organização do código e da separação das responsabilidades dentro de uma aplicação backend.

Também enfrentei dificuldades relacionadas à importação de módulos e ao versionamento com Git. Através da interpretação das mensagens de erro e de tentativas de resolução, consegui identificar os problemas e compreender suas respectivas soluções.

Essa etapa contribuiu para o desenvolvimento da minha autonomia, do raciocínio lógico e da capacidade de solucionar problemas durante a programação.

### 🚀 Próximas etapas

- Estudar os fundamentos do Pydantic.
- Criar os schemas de receitas e despesas.
- Implementar a validação dos dados recebidos pela API.
- Preparar a integração com o PostgreSQL.
- Transformar os endpoints demonstrativos em operações CRUD funcionais.

### 📌 Status do desenvolvimento

- [x] Estrutura inicial do backend
- [x] Endpoints de receitas e despesas
- [x] Modularização das rotas
- [x] Integração com a aplicação principal
- [x] Testes iniciais da API
- [x] Versionamento no GitHub
- [ ] Modelagem e validação de dados
- [ ] Integração com banco de dados
- [ ] CRUD funcional

**Status do dia:** etapa concluída com sucesso. ✅
