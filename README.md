# 📦 Backend

````markdown
# Backend - API Django

API desenvolvida em Django e Django REST Framework para autenticação e gerenciamento de listas e itens.

---

## 📌 Descrição

Este backend fornece:

- Autenticação via Token
- CRUD de listas
- CRUD de itens
- Controle de status (finalizado / não finalizado)

A aplicação foi construída com foco em organização, separação de responsabilidades e consumo por frontend React.

---

## 🚀 Tecnologias Utilizadas

- Python 3
- Django
- Django REST Framework
- SQLite (ambiente de desenvolvimento)

---

## ⚙️ Como Executar o Projeto

### 1️⃣ Clonar o repositório

```bash
git clone <url-do-repositorio>
cd backend
````

### 2️⃣ Criar ambiente virtual

```bash
python -m venv venv
```

### 3️⃣ Ativar ambiente virtual

Windows:

```bash
venv\Scripts\activate
```

Mac/Linux:

```bash
source venv/bin/activate
```

### 4️⃣ Instalar dependências

```bash
pip install -r requirements.txt
```

### 5️⃣ Aplicar migrações

```bash
python manage.py migrate
```

### 6️⃣ Executar servidor

```bash
python manage.py runserver
```

Servidor disponível em:

```
http://127.0.0.1:8000/
```

---

## 🔐 Autenticação

Endpoint para geração de token:

```
POST /api-token-auth/
```

Exemplo de requisição:

```json
{
  "username": "usuario",
  "password": "senha"
}
```

Resposta:

```json
{
  "token": "seu_token_aqui"
}
```

O token deve ser enviado no header:

```
Authorization: Token seu_token_aqui
```

---

## 📁 Estrutura do Projeto

```
backend/
 ├── core/
 ├── backend/
 ├── manage.py
 ├── requirements.txt
 └── README.md
```

---

## 🧪 Ambiente de Desenvolvimento

* Banco utilizado: SQLite
* Configuração voltada para ambiente local


