# Contacts

Agenda de contactos desenvolvida com Django. Permite consultar, pesquisar e gerir contactos através de uma interface web, com autenticação de utilizadores e armazenamento em SQLite.

## Funcionalidades

- Listagem paginada de contactos e pesquisa por nome, telefone ou email.
- Consulta de detalhes, categorias, descrições e fotografias.
- Criação, edição e eliminação de contactos.
- Registo, início e fim de sessão e atualização de perfil.
- Controlo de edição e eliminação pelo proprietário do contacto.
- Administração através do painel Django.

Os contactos marcados como visíveis podem ser consultados sem iniciar sessão. A aplicação não é uma agenda privada por utilizador; utiliza apenas dados fictícios ou autorizados para demonstrações.

## Tecnologias

Python 3 · Django 5.2 · SQLite · HTML · CSS · Pillow

## Instalação

Requer Python 3.12 (recomendado) e Git.

```powershell
git clone https://github.com/Werzaide/Contacts.git
cd Contacts
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

## Executar localmente

No PowerShell, na raiz do repositório, configura uma chave local e ativa o modo de desenvolvimento:

```powershell
$env:DJANGO_SECRET_KEY = .\.venv\Scripts\python.exe -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
$env:DJANGO_DEBUG = "1"
.\.venv\Scripts\python.exe manage.py migrate
.\.venv\Scripts\python.exe manage.py runserver
```

Abre [http://127.0.0.1:8000](http://127.0.0.1:8000) e cria uma conta pela interface. Para preservar sessões entre reinícios, reutiliza uma chave secreta local segura (ver [documentação de desenvolvimento](docs/DEVELOPMENT.md)).

## Estrutura

```text
Contacts/
├── project/             # Configuração Django e rotas principais
├── contact/             # Aplicação de contactos
│   ├── migrations/      # Evolução do esquema da base de dados
│   ├── templates/       # Páginas da aplicação
│   ├── views/           # Contactos, formulários e utilizadores
│   ├── models.py
│   ├── forms.py
│   ├── admin.py
│   ├── urls.py
│   └── tests.py
├── base_templates/      # Templates partilhados
├── base_static/         # CSS global
├── utils/               # Ferramentas de dados fictícios
├── docs/                # Documentação de desenvolvimento
├── manage.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Testes

No mesmo terminal utilizado para configurar o Django:

```powershell
.\.venv\Scripts\python.exe manage.py check
.\.venv\Scripts\python.exe manage.py test
```

A suite de testes usa uma base de dados temporária e verifica a listagem, pesquisa e regras básicas de acesso. Não necessita de dados pessoais.

## Privacidade e configuração

A base de dados, fotografias enviadas, ambiente virtual e configuração local não são versionados. O servidor de desenvolvimento destina-se a execução local. Antes de disponibilizar a aplicação na internet, revê as permissões de leitura, os requisitos de segurança e a [checklist de deployment do Django](https://docs.djangoproject.com/en/5.2/howto/deployment/checklist/).
