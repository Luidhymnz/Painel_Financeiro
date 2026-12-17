# Diário de Desenvolvimento — Dia 04

**Data:** 17/12/2026  
**Projeto:** Aypingo Finance  
**Etapa:** Estruturação do backend e controle de versionamento  
**Status:** Concluído

---

## 01. Objetivo do dia

Dar continuidade ao desenvolvimento do backend do painel financeiro, organizando a estrutura da API, separando responsabilidades entre os arquivos e configurando corretamente o controle de versionamento com Git e GitHub.

## 02. Atividades desenvolvidas

### Estruturação e modularização do backend

Durante esta etapa, reorganizei os endpoints que estavam concentrados no arquivo `main.py`, utilizando o `APIRouter` do FastAPI.

As rotas relacionadas às receitas foram transferidas para um arquivo específico, permitindo uma melhor organização do código e facilitando a implementação de novas funcionalidades futuramente.

A estrutura atual do backend ficou organizada da seguinte maneira:

- `backend/`
  - `main.py`
  - `routes/`
    - `__init__.py`
    - `receitas.py`

O arquivo `main.py` passou a ser responsável pela inicialização, configuração e integração dos módulos da aplicação.

### Configuração da API

Foram adicionadas informações de identificação e documentação da API:

- Título da aplicação;
- Descrição do projeto;
- Versão inicial: 0.1.0.

Também foi realizada a integração das rotas por meio do método `include_router()`.

### Validação dos endpoints

Os endpoints foram testados utilizando a documentação interativa do Swagger.

| Método | Endpoint | Status |
|---|---|---|
| GET | /inicio | Validado |
| GET | /receita | Validado |
| POST | /receita | Validado |
| PUT | /receita | Validado |
| DELETE | /receita | Validado |

Os testes confirmaram o funcionamento da comunicação entre os módulos da API.

Nesta etapa, os endpoints ainda retornam mensagens de confirmação, sem manipulação ou armazenamento de dados reais.

## 03. Controle de versionamento

Também dediquei parte do desenvolvimento ao aprendizado e à configuração do Git.

Durante o processo, identifiquei que o repositório local havia sido inicializado incorretamente na pasta de usuário do Windows.

Para solucionar o problema, realizei as seguintes atividades:

- Identificação da localização incorreta do repositório;
- Preservação da configuração anterior por meio de um backup;
- Inicialização do Git na pasta correta do projeto;
- Criação e configuração do arquivo `.gitignore`;
- Verificação dos arquivos que seriam versionados;
- Criação de um commit local;
- Conexão com o repositório remoto no GitHub;
- Integração dos históricos local e remoto, preservando os commits anteriores.

A publicação das alterações foi preparada por meio do comando `git push`.

## 04. Comandos aprendidos

| Comando | Finalidade |
|---|---|
| git init | Inicializar um repositório |
| git status | Verificar o estado dos arquivos |
| git add | Preparar alterações |
| git commit | Registrar uma versão |
| git log | Consultar o histórico |
| git remote | Gerenciar repositórios remotos |
| git fetch | Buscar informações remotas |
| git merge | Integrar históricos |
| git push | Enviar alterações |
| git branch | Gerenciar branches |
| git check-ignore | Verificar regras de exclusão |
| git rev-parse | Consultar informações do repositório |

## 05. Dificuldades encontradas

Durante o desenvolvimento, encontrei algumas dificuldades relacionadas à integração dos módulos Python e à configuração do Git.

Entre elas:

- Erro de reconhecimento do objeto `router`;
- Inicialização do Git em um diretório incorreto;
- Identificação de arquivos temporários do Python;
- Existência de históricos independentes entre o repositório local e o remoto.

Essas dificuldades foram importantes para compreender melhor o funcionamento das ferramentas e desenvolver minha capacidade de identificar e solucionar problemas.

## 06. Conhecimentos adquiridos

- Arquitetura modular;
- Separação de responsabilidades;
- Organização de endpoints;
- Utilização do APIRouter;
- Importação de módulos Python;
- Documentação de APIs com Swagger;
- Controle de versionamento;
- Integração de históricos Git;
- Organização de repositórios.

## 07. Próximas etapas

- [ ] Estudar os fundamentos do Pydantic.
- [ ] Criar a pasta `schemas`.
- [ ] Desenvolver o modelo de dados de receitas.
- [ ] Implementar validações de dados.
- [ ] Desenvolver o CRUD funcional.
- [ ] Implementar os endpoints de despesas.
- [ ] Integrar um banco de dados.
- [ ] Aprofundar os conhecimentos em Git e GitHub.

## 08. Considerações finais

O desenvolvimento de hoje representou um avanço importante na organização do projeto. Além de concluir a estrutura inicial da API, consegui compreender melhor a importância da modularização e do controle de versionamento no desenvolvimento de software.

Mais do que implementar funcionalidades, busquei entender o propósito de cada comando e cada alteração realizada, construindo uma base de conhecimento que será utilizada nas próximas etapas do projeto.

---

*Desenvolvido e documentado por André Luidhy Menezes Barbosa.*
