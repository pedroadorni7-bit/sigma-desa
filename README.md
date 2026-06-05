# Sigma Challenge - Stock Control System

Sistema de controle de estoque e análise geoespacial desenvolvido como solução para o desafio técnico da Sigma.

## Descrição

A aplicação permite o gerenciamento de produtos, controle de movimentações de caixa, autenticação de usuários utilizando JWT e análise geoespacial através de arquivos GeoJSON.

Além disso, o sistema é capaz de identificar automaticamente o uso do solo correspondente a uma coordenada geográfica (latitude e longitude), armazenando essas informações em banco de dados.

---

## Objetivo

Desenvolver uma aplicação Full Stack utilizando FastAPI, React e PostgreSQL, contemplando autenticação, gerenciamento de estoque, controle de movimentações financeiras e funcionalidades GIS baseadas em GeoJSON.

O projeto foi desenvolvido como solução para o desafio técnico da Sigma, demonstrando conhecimentos em desenvolvimento backend, frontend, banco de dados, containerização e processamento geoespacial.

---

## Modelo de Dados

Principais entidades do sistema:

### Users

Responsável pelo cadastro e autenticação dos usuários.

### Produtos

Armazena as informações dos produtos cadastrados no sistema.

### MovimentacoesCaixa

Registra entradas e saídas financeiras associadas aos produtos.

### PontosGIS

Armazena coordenadas geográficas (latitude e longitude) juntamente com a descrição do uso do solo identificado automaticamente.

### Relacionamentos

* Produtos → Movimentações de Caixa
* PontosGIS → Uso do Solo (identificado espacialmente através do GeoJSON)

---

## Diferenciais

* Autenticação baseada em JWT
* Senhas armazenadas utilizando hash seguro
* Integração completa entre React e FastAPI
* Containerização utilizando Docker e Docker Compose
* Persistência de dados com PostgreSQL
* Processamento geoespacial utilizando GeoJSON
* Identificação automática do uso do solo através de coordenadas geográficas
* API documentada automaticamente através do Swagger/OpenAPI

---

## Funcionalidades

### Autenticação e Segurança

* Cadastro de usuários
* Login com JWT
* Hash de senhas
* Controle de acesso através de token

### Produtos

* Cadastro de produtos
* Listagem de produtos
* Exclusão de produtos

### Caixa

* Registro de entradas
* Registro de saídas
* Histórico de movimentações

### GIS (GeoJSON)

#### Parte 4.1

* Listagem dos usos do solo
* Consulta da área total por uso do solo

#### Parte 4.2

* Cadastro de pontos geográficos
* Identificação automática do uso do solo através de latitude e longitude
* Armazenamento das informações no banco de dados
* Consulta dos pontos cadastrados

---

## Tecnologias Utilizadas

### Backend

* Python
* FastAPI
* SQLAlchemy
* PostgreSQL
* Pydantic
* JWT (Python-Jose)
* Passlib
* Shapely
* Uvicorn

### Frontend

* React
* Vite
* JavaScript
* Fetch API

### Infraestrutura

* Docker
* Docker Compose

### GIS

* GeoJSON
* Processamento espacial com Shapely

---

## Arquitetura

* Frontend SPA (React)
* Backend REST API (FastAPI)
* Banco de Dados PostgreSQL
* Containerização com Docker
* Processamento espacial utilizando GeoJSON e Shapely

---

## Estrutura do Projeto

```text
Sigma_Desa
│
├── backend
│   ├── app
│   ├── data
│   │   └── uso_ocupacao_teste.geojson
│   ├── main.py
│   └── requirements.txt
│
├── frontend
│
├── docker-compose.yml
│
└── README.md
```

---

## Containers

O ambiente é composto por três containers:

* PostgreSQL
* Backend FastAPI
* Frontend React

---

## Como Executar

### Docker

```bash
docker compose up --build
```

### Backend

Documentação Swagger:

```text
http://127.0.0.1:8000/docs
```

### Frontend

```text
http://localhost:5173
```

---

## Principais Endpoints

### Autenticação

```http
POST /login
```

### Produtos

```http
GET /produtos
POST /produtos
DELETE /produtos/{id}
```

### Caixa

```http
GET /caixa
POST /caixa
```

### GIS

```http
GET /gis/usos-solo
GET /gis/area/{uso}
POST /gis/ponto
GET /gis/pontos
```

---

## Postman Collection

O projeto inclui uma Collection do Postman para facilitar os testes da API.

Arquivo:
- Sigma_Challenge_Collection.json

Endpoints disponíveis:

### Autenticação
- POST /login

### Produtos
- GET /produtos
- POST /produtos

### Caixa
- GET /caixa

### GIS
- GET /gis/usos-solo
- POST /gis/ponto

Para utilizar:

1. Abra o Postman.
2. Clique em Import.
3. Selecione o arquivo Sigma_Challenge_Collection.json.
4. Execute as requisições disponíveis.

---

## Autor

Pedro Ferreira Adorni

Desenvolvido como solução para o desafio técnico Sigma.
