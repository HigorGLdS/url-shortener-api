# 🔗 URL Shortener API

Um **encurtador de URLs** desenvolvido em **Python com FastAPI**, focado em boas práticas de backend, performance e observabilidade.  
O projeto inclui **cache com Redis**, **rate limiting**, **expiração de links**, **dashboard de analytics** e **testes automatizados**.

> Projeto criado com foco em aprendizado prático e portfólio backend.

---

## 🚀 Funcionalidades

- 🔗 Encurtamento de URLs
- ⏳ Expiração automática de links
- 🔄 Cache com Redis para redirects rápidos
- 🧠 Rate limiting por IP
- 📊 Analytics de cliques por URL
- 🧪 Testes automatizados com Pytest
- ⚡ API assíncrona com FastAPI
- 🗄️ Persistência com SQLAlchemy + SQLite (dev/test)

---

## 🛠️ Tecnologias Utilizadas

- **Python 3.13**
- **FastAPI**
- **SQLAlchemy**
- **Pydantic**
- **Redis**
- **Pytest**
- **Uvicorn**
- **SQLite**

---

## 📦 Estrutura do Projeto
url_shortener/
├── app/
│ ├── main.py
│ ├── models.py
│ ├── schemas.py
│ ├── crud.py
│ ├── database.py
│ └── redis_client.py
├── tests/
│ └── test_main.py
├── urls.db
├── requirements.txt
├── .gitignore
└── README.md

---

## ▶️ Como Executar o Projeto

### 1️⃣ Clonar o repositório

```bash
git clone https://github.com/seu-usuario/url-shortener.git
cd url-shortener

```
### 2️⃣ Criar ambiente virtual
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows

```
3️⃣ Instalar dependências
```bash
pip install -r requirements.txt

```
4️⃣ Subir o Redis
```bash
Necessário para cache e rate limiting

docker run -p 6379:6379 redis


ou usando Redis local.

```
5️⃣ Rodar a API
uvicorn app.main:app --reload
```bash
Acesse a documentação interativa em:
👉 http://localhost:8000/docs

🧪 Executar Testes
python -m pytest -v

📊 Endpoints Principais
Encurtar URL
POST /shorten

Redirecionamento
GET /{short_code}

Analytics
GET /analytics/{short_code}

```
👤 Autor
```bash
Desenvolvido por Higor Gabriel
🔗 LinkedIn: (https://www.linkedin.com/in/higor-gabriel-lima-da-silva-372454177/)
🐙 GitHub: (https://github.com/HigorGLdS)