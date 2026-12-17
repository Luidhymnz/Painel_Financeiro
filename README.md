<div align="center">

# <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=800&size=38&duration=3000&pause=1000&color=38BDF8&center=true&vCenter=true&width=850&height=90&lines=PAINEL+FINANCEIRO" alt="Painel Financeiro" />

**Sistema web para gerenciamento e acompanhamento de finanças pessoais.**

</div>

---


![Status](https://img.shields.io/badge/Status-Em%20desenvolvimento-yellow?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-blue?style=for-the-badge&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/Backend-FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/Database-PostgreSQL-4169E1?style=for-the-badge&logo=postgresql&logoColor=white)

</div>

---

## Sobre o projeto

O **Painel Financeiro** é um projeto de desenvolvimento de uma aplicação para gerenciamento de finanças pessoais.

A proposta é oferecer um ambiente simples e organizado no qual o usuário possa registrar suas receitas e despesas, acompanhar seu saldo e visualizar informações que ajudem no controle financeiro.

O desenvolvimento será realizado por etapas. Inicialmente, o foco será construir a estrutura do sistema e suas funcionalidades essenciais em uma aplicação web. Em uma etapa futura, o projeto poderá evoluir para um aplicativo mobile, reutilizando a API e a estrutura de dados desenvolvidas para o sistema.

Este projeto está em desenvolvimento e suas funcionalidades serão implementadas gradualmente.

## Objetivos

- Centralizar o registro de receitas e despesas.
- Organizar movimentações por categorias.
- Acompanhar saldos e histórico financeiro.
- Disponibilizar informações de forma clara.
- Construir uma base segura e preparada para futuras expansões.

## Funcionalidades planejadas

### Etapa 1 — Estrutura e núcleo financeiro

- [ ] Configuração da aplicação e da API.
- [ ] Modelagem inicial do banco de dados.
- [ ] Cadastro, consulta, edição e exclusão de receitas.
- [ ] Cadastro, consulta, edição e exclusão de despesas.
- [ ] Organização por categorias.
- [ ] Cálculo e consulta de saldo.

### Etapa 2 — Usuários e segurança

- [ ] Cadastro e autenticação de usuários.
- [ ] Perfil e configurações da conta.
- [ ] Controle de acesso aos dados de cada usuário.
- [ ] Proteção de credenciais e informações financeiras.

### Etapa 3 — Painel e relatórios

- [ ] Dashboard com resumo financeiro.
- [ ] Filtros por período e categoria.
- [ ] Histórico de movimentações.
- [ ] Gráficos de receitas e despesas.
- [ ] Relatórios financeiros.

### Etapa 4 — Evolução mobile

- [ ] Planejamento da experiência para dispositivos móveis.
- [ ] Desenvolvimento de aplicativo mobile.
- [ ] Integração do aplicativo com a API.
- [ ] Sincronização dos dados entre as plataformas.

> A versão mobile é uma possibilidade futura. O foco atual é desenvolver e consolidar a aplicação web.

## Tecnologias

| Tecnologia | Utilização |
|:---|:---|
| Python | Linguagem principal do Backend |
| FastAPI | Desenvolvimento da API |
| PostgreSQL | Banco de dados relacional |
| DBeaver | Administração e consulta do banco |
| Git e GitHub | Versionamento e hospedagem do código |
| VS Code | Ambiente de desenvolvimento |

As tecnologias da interface web e do futuro aplicativo mobile serão definidas conforme a evolução do projeto.

## Arquitetura prevista

A aplicação será organizada em partes com responsabilidades distintas:

- **Frontend:** interface utilizada pelo usuário.
- **API:** camada de comunicação entre a interface e o Backend.
- **Backend:** regras de negócio, validações e processamento das operações.
- **Banco de dados:** armazenamento das informações dos usuários e das movimentações financeiras.

A API será desenvolvida de forma que possa atender à aplicação web inicialmente e, futuramente, a um aplicativo mobile.

## Estrutura atual do projeto

```text
Painel_financeiro/
├── backend/
│   └── main.py
├── venv/
└── README.md
```

A estrutura será ampliada conforme novas funcionalidades forem implementadas.

O ambiente virtual (`venv`) é utilizado localmente e não deve ser enviado ao repositório.

## Como executar

As instruções serão completadas à medida que a aplicação estiver pronta para execução. No momento, o projeto está na etapa inicial de configuração do ambiente e construção da API.

### Preparação do ambiente

1. Clone o repositório.
2. Acesse a pasta do projeto.
3. Crie e ative um ambiente virtual.
4. Instale as dependências necessárias.

**Exemplo no Windows (PowerShell):**

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install fastapi uvicorn
```

Quando a primeira rota estiver implementada, a aplicação poderá ser iniciada a partir da pasta raiz com:

```bash
uvicorn backend.main:app --reload
```

A documentação interativa da API ficará disponível em:

`http://127.0.0.1:8000/docs`

Enquanto o servidor estiver em execução.

## Segurança e privacidade

Como o sistema lidará com informações financeiras, segurança será considerada desde o início do desenvolvimento.

Entre os pontos previstos estão:

- Autenticação e autorização de usuários.
- Senhas armazenadas com algoritmos de hash apropriados.
- Validação dos dados recebidos pela API.
- Separação dos dados por usuário.
- Proteção das informações durante a comunicação.

Esses mecanismos serão estudados e implementados nas etapas apropriadas.

## Status do desenvolvimento

O projeto está em fase inicial. Até o momento, foram definidos o objetivo, as tecnologias principais e a estrutura inicial do Backend, além dos primeiros estudos de Python, FastAPI, rotas e métodos HTTP.

As funcionalidades descritas neste README representam o planejamento e ainda não devem ser consideradas implementadas.

---

<div align="center">

**Painel Financeiro**

*Projeto pessoal de desenvolvimento de software.*

</div>
