# Painel_Financeiro
# Diário de Desenvolvimento — Dia 01

**Etapa:** Preparação do ambiente e fundamentos do Backend  
**Status:** Em desenvolvimento

---

## 1. Objetivo do projeto

O Aypingo Finance é um projeto de desenvolvimento de um painel de controle financeiro pessoal.

O objetivo é construir uma aplicação web que permita organizar e acompanhar a vida financeira, com funcionalidades como:

- Cadastro de receitas e despesas.
- Visualização do saldo financeiro.
- Organização por categorias.
- Controle de contas e cartões.
- Relatórios financeiros.
- Metas financeiras.

O desenvolvimento começará com uso pessoal, priorizando segurança, organização e funcionalidades essenciais.

Integração bancária, WhatsApp e inteligência artificial serão possibilidades futuras.

## 2. Tecnologias escolhidas

| Tecnologia | Finalidade |
|---|---|
| Python | Linguagem principal do Backend |
| FastAPI | Construção da API |
| PostgreSQL | Banco de dados |
| DBeaver | Gerenciamento do banco |
| VS Code | Ambiente de desenvolvimento |
| Git | Controle de versão |
| GitHub | Armazenamento do código e documentação |

## 3. Preparação do ambiente

### Python

Definido como linguagem principal do Backend.

### Pip

Gerenciador de pacotes do Python, utilizado para instalar bibliotecas e ferramentas.

### Ambiente virtual (venv)

Foi criado um ambiente virtual chamado `venv`.

Sua função é isolar as dependências de cada projeto, evitando conflitos entre bibliotecas e versões.

**Conceitos aprendidos:**

- Cada projeto pode possuir suas próprias dependências.
- A exclusão do ambiente virtual não apaga o código-fonte.
- As bibliotecas instaladas naquele ambiente deixam de estar disponíveis.
- A instalação principal do Python permanece no computador.

## 4. Estrutura inicial do projeto

Pasta principal: `Painel_financeiro`

Estrutura criada:

```text
Painel_financeiro/
│
├── backend/
│   └── main.py
│
└── venv/
```

A pasta `backend` armazenará os arquivos responsáveis pelo processamento e funcionamento interno da aplicação.

O arquivo `main.py` será o ponto inicial da aplicação FastAPI.

## 5. Fundamentos de arquitetura web

### Frontend

Parte visual e interativa do sistema.

Exemplos no Aypingo:

- Tela de login.
- Painel financeiro.
- Formulários.
- Gráficos e relatórios.

### Backend

Responsável pela lógica e pelo processamento do sistema.

Suas responsabilidades incluem:

- Validar informações.
- Processar operações.
- Verificar autenticação.
- Controlar permissões.
- Consultar e atualizar o banco de dados.

### API

Significa *Application Programming Interface*.

É uma interface de comunicação que estabelece como diferentes partes de um sistema trocam informações.

No Aypingo, permitirá a comunicação entre Frontend e Backend.

### Banco de dados

Responsável por armazenar as informações financeiras e os dados necessários ao funcionamento do sistema.

Tecnologia escolhida: PostgreSQL.

### Fluxo básico de comunicação

```text
USUÁRIO
   |
   v
FRONTEND
   |
   v
API
   |
   v
BACKEND
   |
   v
BANCO DE DADOS
```

Exemplo: o usuário solicita a consulta de despesas. O Frontend envia a solicitação pela API, o Backend processa a requisição, consulta o banco de dados e devolve os resultados.

## 6. Fundamentos de Python

### Variáveis

Uma variável funciona como um espaço identificado utilizado para armazenar informações.

```python
nome = "André"
saldo = 650.00
```

### Tipos de dados

| Tipo | Finalidade | Exemplo |
|---|---|---|
| `str` | Texto | `"André"` |
| `int` | Número inteiro | `25` |
| `float` | Número decimal | `650.50` |
| `bool` | Valor lógico | `True` ou `False` |

### Input

A função `input()` permite receber informações fornecidas pelo usuário.

```python
nome = input("Digite seu nome: ")
```

### Print

A função `print()` exibe informações na saída do programa.

```python
print("Bem-vindo ao Aypingo!")
```

### Return

O comando `return` devolve um resultado produzido por uma função.

Diferença fundamental:

- `print()` exibe uma informação.
- `return` devolve um valor que poderá ser utilizado em outras partes do programa.

## 7. Orientação a objetos: classes e instâncias

### Classe

Uma classe funciona como um modelo que define características e comportamentos para os objetos que serão criados a partir dela.

### Instância ou objeto

Uma instância é um objeto concreto criado a partir de uma classe.

Analogia utilizada:

- Classe: projeto de fabricação de um carro.
- Instância: carro fabricado a partir daquele projeto.

### Aplicação no FastAPI

```python
app = FastAPI()
app2 = FastAPI()
```

Entendimento:

- `FastAPI` é a classe.
- `app` é uma instância.
- `app2` é outra instância.
- As duas instâncias foram criadas a partir da mesma classe.

A pasta `backend` não é uma classe: ela é apenas uma estrutura de organização dos arquivos.

## 8. Introdução ao FastAPI

FastAPI é um framework Python utilizado para construir APIs.

Estrutura inicial apresentada:

```python
from fastapi import FastAPI

app = FastAPI()
```

Entendimento:

- `from`: indica de onde estamos importando algo.
- `fastapi`: biblioteca utilizada.
- `import`: importa um recurso.
- `FastAPI`: classe disponibilizada pelo framework.
- `app`: variável que recebe a instância criada.

### Rotas e decoradores

Estrutura apresentada:

```python
@app.get("/")
```

Essa estrutura utiliza um decorador Python para registrar uma rota na aplicação.

- `@`: indica a utilização de um decorador.
- `app`: instância da aplicação.
- `.get()`: registra uma rota que aceita requisições HTTP do tipo GET.
- `"/"`: caminho principal da aplicação.

A rota não cria uma nova instância. Ela registra um comportamento na aplicação existente, associando um caminho e um método HTTP a uma função.

## 9. Métodos HTTP

Os métodos HTTP indicam o tipo de operação solicitada ao servidor.

| Método | Finalidade | Exemplo no Aypingo |
|---|---|---|
| `GET` | Consultar informações | Consultar despesas |
| `POST` | Enviar ou cadastrar informações | Registrar receita |
| `PUT` | Atualizar informações | Alterar despesa |
| `DELETE` | Excluir informações | Remover lançamento |

Esses métodos serão utilizados na construção dos endpoints da API.

## 10. Segurança: conceitos iniciais

Foi discutida a importância de não armazenar senhas diretamente no banco de dados.

O Backend deverá validar credenciais utilizando senhas armazenadas por meio de funções de hash apropriadas.

Também foi planejada a utilização de autenticação em dois fatores (2FA), com aplicativos autenticadores compatíveis com TOTP.

Esses mecanismos serão estudados e implementados em etapas futuras.

## 11. Decisões de arquitetura

1. Desenvolver uma aplicação web.
2. Utilizar Python no Backend.
3. Utilizar FastAPI para construir a API.
4. Utilizar PostgreSQL para armazenamento.
5. Começar com gerenciamento financeiro manual.
6. Implementar autenticação e segurança.
7. Priorizar funcionalidades essenciais antes de integrações externas.

## 12. Estado atual do desenvolvimento

### Realizado

- Definição da proposta inicial do projeto.
- Escolha das tecnologias.
- Configuração inicial do ambiente Python.
- Criação e ativação do ambiente virtual.
- Criação da pasta `Painel_financeiro`.
- Criação da pasta `backend`.
- Criação do arquivo `main.py`.
- Estudo dos fundamentos de arquitetura web.
- Estudo inicial de classes e instâncias.
- Introdução ao FastAPI.
- Introdução às rotas e métodos HTTP.

### Próxima etapa

Construir e compreender o primeiro endpoint da aplicação, conectando uma função
