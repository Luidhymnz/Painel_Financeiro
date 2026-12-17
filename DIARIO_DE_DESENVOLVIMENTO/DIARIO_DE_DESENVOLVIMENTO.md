# AYPINGO FINANCE

## Diário de Desenvolvimento --- Registro 01

**Projeto:** Aypingo Finance\
**Etapa:** Preparação do ambiente e fundamentos do Backend\
**Registro:** 01\
**Status:** Em desenvolvimento

------------------------------------------------------------------------

## 1. Objetivo do projeto

O Aypingo Finance é um projeto de desenvolvimento de um painel de
controle financeiro pessoal.

A proposta inicial é construir uma aplicação web que permita organizar e
acompanhar a vida financeira, oferecendo recursos como:

-   Cadastro e gerenciamento de receitas.
-   Cadastro e gerenciamento de despesas.
-   Visualização do saldo financeiro.
-   Organização por categorias.
-   Controle de contas e cartões.
-   Relatórios financeiros.
-   Metas e acompanhamento financeiro.

O projeto começará com uso pessoal, priorizando segurança, organização e
funcionalidades essenciais. Recursos como integração bancária, WhatsApp
e inteligência artificial poderão ser incorporados futuramente.

## 2. Tecnologias e ferramentas definidas

  Tecnologia           Finalidade
  -------------------- -----------------------------------------
  Python               Linguagem principal do Backend
  FastAPI              Construção da API
  PostgreSQL           Banco de dados
  DBeaver              Gerenciamento visual do banco
  Visual Studio Code   Ambiente de desenvolvimento
  Git                  Controle de versão
  GitHub               Armazenamento e documentação do projeto

## 3. Preparação do ambiente

### 3.1. Python

Python foi definido como a linguagem principal do Backend. É uma
linguagem de programação utilizada para desenvolver aplicações,
automatizar processos, trabalhar com dados e construir sistemas.

### 3.2. Pip

O pip é o gerenciador de pacotes do Python. Sua função é permitir a
instalação de bibliotecas e ferramentas que ampliam os recursos
disponíveis para o desenvolvimento.

### 3.3. Ambiente virtual (venv)

Foi criado um ambiente virtual chamado `venv`.

O ambiente virtual permite manter as dependências de um projeto isoladas
das dependências de outros projetos.

**Por que isso é importante?**

Imagine dois projetos que utilizam versões diferentes de uma mesma
biblioteca. Se ambos compartilharem o mesmo ambiente, poderão ocorrer
conflitos. Com ambientes virtuais separados, cada projeto pode ter suas
próprias dependências.

**O que acontece se o ambiente virtual for excluído?**

-   Os arquivos do projeto continuam existindo.
-   O código-fonte não é apagado.
-   As bibliotecas instaladas naquele ambiente deixam de estar
    disponíveis.
-   A instalação principal do Python permanece no computador.

## 4. Organização inicial do projeto

Foi escolhida a pasta principal `Painel_financeiro`.

Dentro dela, iniciamos a organização do Backend.

Estrutura inicial:

``` text
Painel_financeiro/
│
├── backend/
│   └── main.py
│
└── venv/
```

A pasta `backend` armazenará os arquivos responsáveis pelo processamento
e funcionamento interno da aplicação.

O arquivo `main.py` será o ponto inicial da aplicação FastAPI.

## 5. Fundamentos de arquitetura

Antes de começar a desenvolver as funcionalidades, foram estudados os
componentes principais de uma aplicação web.

### 5.1. Frontend

É a parte visual e interativa da aplicação. É onde o usuário acessa o
painel, visualiza informações, preenche formulários e interage com o
sistema.

Exemplos no Aypingo:

-   Tela de login.
-   Painel financeiro.
-   Formulário de receitas.
-   Gráficos e relatórios.

### 5.2. Backend

É a parte responsável pela lógica e pelo processamento do sistema.

Suas responsabilidades incluem:

-   Validar informações.
-   Processar operações.
-   Verificar autenticação.
-   Controlar permissões.
-   Consultar e atualizar o banco de dados.

### 5.3. API

API significa *Application Programming Interface*.

É uma interface de comunicação que estabelece como diferentes partes de
um sistema podem trocar informações.

No Aypingo, a API permitirá que o Frontend envie solicitações ao Backend
e receba respostas.

### 5.4. Banco de dados

O banco de dados será responsável por armazenar as informações
financeiras e os dados necessários ao funcionamento do sistema.

Foi escolhido o PostgreSQL.

### 5.5. Fluxo básico de uma aplicação

``` text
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

Exemplo: quando o usuário quiser consultar suas despesas, o Frontend
enviará uma solicitação pela API. O Backend processará a solicitação,
consultará o banco de dados e devolverá os resultados.

## 6. Fundamentos de Python

### 6.1. Variáveis

Uma variável funciona como um espaço identificado utilizado para
armazenar uma informação.

``` python
nome = "André"
saldo = 650.00
```

Nesse exemplo:

-   `nome` armazena um texto.
-   `saldo` armazena um número decimal.

### 6.2. Tipos de dados

  Tipo      Finalidade       Exemplo
  --------- ---------------- -------------------
  `str`     Texto            `"André"`
  `int`     Número inteiro   `25`
  `float`   Número decimal   `650.50`
  `bool`    Valor lógico     `True` ou `False`

### 6.3. Input

A função `input()` permite receber informações fornecidas pelo usuário.

``` python
nome = input("Digite seu nome: ")
```

### 6.4. Print

A função `print()` exibe informações na saída do programa.

``` python
print("Bem-vindo ao Aypingo!")
```

### 6.5. Return

O comando `return` devolve um resultado produzido por uma função.

É importante diferenciá-lo de `print()`:

-   `print()` exibe uma informação.
-   `return` devolve um valor para que ele possa ser utilizado em outras
    partes do programa.

## 7. Orientação a objetos: classes e instâncias

Foi introduzida a diferença entre classe e objeto (instância).

### 7.1. Classe

Uma classe funciona como um modelo que define características e
comportamentos para os objetos que serão criados a partir dela.

### 7.2. Instância ou objeto

Uma instância é um objeto concreto criado a partir de uma classe.

Analogia utilizada:

-   Classe: projeto de fabricação de um carro.
-   Instância: carro fabricado a partir daquele projeto.

### 7.3. Aplicação no FastAPI

``` python
app = FastAPI()
app2 = FastAPI()
```

Nesse exemplo:

-   `FastAPI` é a classe.
-   `app` é uma instância.
-   `app2` é outra instância.
-   As duas instâncias foram criadas a partir da mesma classe.

A pasta `backend` não é uma classe. Ela serve para organizar os arquivos
do projeto.

## 8. Introdução ao FastAPI

O FastAPI é um framework Python utilizado para construir APIs.

Foi apresentada a estrutura inicial de uma aplicação:

``` python
from fastapi import FastAPI

app = FastAPI()
```

Entendimento dos elementos:

-   `from`: indica de onde estamos importando algo.
-   `fastapi`: biblioteca utilizada.
-   `import`: importa um recurso da biblioteca.
-   `FastAPI`: classe disponibilizada pelo framework.
-   `app`: variável que recebe a instância criada.

### 8.1. Rotas e decoradores

Foi introduzida a seguinte estrutura:

``` python
@app.get("/")
```

Essa estrutura utiliza um decorador Python para registrar uma rota na
aplicação.

Entendimento dos elementos:

-   `@`: indica a utilização de um decorador.
-   `app`: instância da aplicação.
-   `.get()`: registra uma rota que aceita requisições HTTP do tipo GET.
-   `"/"`: caminho principal da aplicação.

A rota não cria outra instância. Ela registra um comportamento na
aplicação existente, associando o caminho e o método HTTP a uma função.

## 9. Introdução aos métodos HTTP

Os métodos HTTP indicam o tipo de operação solicitada ao servidor.

  Método     Finalidade                        Aplicação no Aypingo
  ---------- --------------------------------- -----------------------
  `GET`      Consultar informações             Consultar despesas
  `POST`     Enviar ou cadastrar informações   Registrar uma receita
  `PUT`      Atualizar informações             Alterar uma despesa
  `DELETE`   Excluir informações               Remover um lançamento

Esses métodos serão utilizados na construção dos endpoints da API.

## 10. Segurança: conceitos iniciais

Foi discutida a importância de não armazenar senhas diretamente no banco
de dados.

O Backend deverá validar as credenciais dos usuários utilizando senhas
armazenadas por meio de funções de hash apropriadas.

Também foi planejada a utilização de autenticação em dois fatores (2FA),
com aplicativos autenticadores compatíveis com TOTP.

Esses mecanismos serão estudados e implementados em etapas futuras.

## 11. Decisões de arquitetura

As decisões iniciais do projeto foram:

1.  Desenvolver uma aplicação web.
2.  Utilizar Python no Backend.
3.  Utilizar FastAPI para construir a API.
4.  Utilizar PostgreSQL para armazenamento.
5.  Começar com gerenciamento financeiro manual.
6.  Implementar autenticação e segurança.
7.  Priorizar as funcionalidades essenciais antes de integrações
    externas.

## 12. Estado atual do desenvolvimento

### Etapas realizadas

-   Definição da proposta inicial do projeto.
-   Escolha das principais tecnologias.
-   Instalação e configuração inicial do ambiente Python.
-   Criação do ambiente virtual `venv`.
-   Ativação do ambiente virtual.
-   Criação da pasta `Painel_financeiro`.
-   Criação da pasta `backend`.
-   Criação do arquivo `main.py`.
-   Estudo dos fundamentos de arquitetura web.
-   Estudo inicial de classes, instâncias, FastAPI e métodos HTTP.

### Próxima etapa

Construir e compreender o primeiro endpoint da aplicação, conectando uma
função Python a uma rota FastAPI.

**Observação:** a estrutura inicial do arquivo `main.py` foi planejada,
mas a implementação e a execução da aplicação ainda precisam ser
verificadas e registradas.

## 13. Registro de evolução

Este diário será atualizado conforme o desenvolvimento avançar.

O objetivo não é apenas concluir o Aypingo Finance, mas documentar o
processo de aprendizagem, as decisões técnicas, os erros encontrados e
as soluções implementadas.

**Princípio do desenvolvimento:**

> Construir entendendo. Aprender praticando. Evoluir documentando.

**Projeto em andamento --- Aypingo Finance.**
