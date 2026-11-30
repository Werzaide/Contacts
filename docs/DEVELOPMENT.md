# Desenvolvimento

## Configuração persistente local

O Django utiliza `DJANGO_SECRET_KEY`, `DJANGO_DEBUG` e `DJANGO_ALLOWED_HOSTS` do ambiente. A configuração existente em `project/local_settings.py` também é suportada e prevalece. Esse ficheiro é ignorado pelo Git.

Para preservar a chave entre terminais, cria esse ficheiro localmente com:

```python
SECRET_KEY = "substituir-por-uma-chave-gerada"
DEBUG = True
ALLOWED_HOSTS = ["localhost", "127.0.0.1", "[::1]"]
```

Substitui o exemplo pelo resultado de:

```powershell
.\.venv\Scripts\python.exe -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

Nunca reutilizes uma chave publicada anteriormente nem a partilhes. O modo DEBUG deve estar desligado fora do desenvolvimento local.

## Administração

```powershell
.\.venv\Scripts\python.exe manage.py createsuperuser
```

Acede a `/admin/` para administrar contactos e categorias.

## Dados fictícios

Instala as dependências específicas de desenvolvimento:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements-dev.txt
```

O script `utils/create_contacts.py` gera contactos e categorias fictícios.

**Aviso:** este script elimina os contactos e categorias existentes antes de gerar os dados. Utiliza exclusivamente uma base de dados descartável de desenvolvimento, nunca uma base de dados real.

## Histórico

As instruções de criação inicial do projeto foram preservadas em [archive/initial-commands.md](archive/initial-commands.md). Para instalar este repositório já existente, segue o README da raiz.
