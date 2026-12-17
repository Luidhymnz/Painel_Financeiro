# Diário de Estudos — Dia 02

**Projeto:** Painel Financeiro  
**Área:** Desenvolvimento Backend  
**Linguagem:** Python  
**Tecnologia:** FastAPI

## 1. Conteúdos estudados

### 1.1. Endpoints com FastAPI
- Revisão da criação de endpoints.
- Compreensão do método HTTP `GET`.
- Criação de rotas utilizando `@app.get()`.
- Relação entre rota, função e resposta (`return`).
- Introdução aos parâmetros de rota (*Path Parameters*).
- Entendimento inicial de como receber um identificador (`id`) pela URL.

### 1.2. Instalação e importação de pacotes
- Utilização do `pip` para instalar bibliotecas.
- Comando de instalação: `pip install nome_do_pacote`.
- Diferença entre instalar e importar um pacote.
- Utilização de `import` e `from ... import ...`.
- Diferença entre o nome do pacote (`fastapi`) e a classe (`FastAPI`).
- Diferença entre bibliotecas externas e biblioteca padrão do Python.

### 1.3. Ambientes virtuais
- Revisão da criação de ambientes virtuais.
- Comando: `python -m venv nome_do_ambiente`.
- Ativação pelo PowerShell no Windows.
- Desativação utilizando `deactivate`.
- Identificação do ambiente ativo pelo terminal.
- Compreensão da estrutura de diretórios e do caminho de ativação.

## 2. Comandos praticados

**Criar ambiente virtual:**
```powershell
python -m venv .venv
```

**Ativar no PowerShell:**
```powershell
.\.venv\Scripts\Activate.ps1
```

**Desativar:**
```powershell
deactivate
```

**Instalar FastAPI:**
```powershell
pip install fastapi
```

**Importar a classe FastAPI:**
```python
from fastapi import FastAPI
```

## 3. Aprendizados consolidados

- Compreendi que instalar um pacote e importá-lo são etapas diferentes.
- Entendi a estrutura básica dos comandos do `pip`.
- Aprendi a identificar a diferença entre pacote e classe.
- Reforcei a criação, ativação e desativação de ambientes virtuais.
- Compreendi a estrutura básica de um endpoint e sua função dentro de uma API.

## 4. Dificuldades identificadas

- Ainda tenho dificuldade em transformar uma ideia em código sem receber um exemplo.
- Preciso desenvolver mais segurança na construção da sintaxe dos endpoints.
- Os parâmetros de rota (`{id}`) ainda precisam de reforço prático.
- Preciso continuar praticando a escrita dos caminhos de ativação dos ambientes virtuais no PowerShell.

## 5. Próximos passos

1. Revisar a criação de endpoints sem copiar exemplos.
2. Praticar parâmetros de rota e entender como os valores chegam às funções.
3. Criar endpoints simples relacionados às despesas do Painel Financeiro.
4. Reforçar a diferença entre pacotes, módulos, classes e objetos.
5. Continuar a construção da API com FastAPI.

## 6. Avaliação do dia

**Resultado:** Bom progresso na compreensão dos fundamentos do ambiente Python e da estrutura de uma API.

**Observação:** A parte teórica está avançando, mas a construção independente do código ainda precisa de prática. O objetivo é desenvolver autonomia para interpretar um problema e transformá-lo em código, compreendendo cada linha escrita.

**Status:** Dia 02 concluído.
