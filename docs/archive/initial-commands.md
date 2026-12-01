# Original setup commands

Historical notes from the initial Django project setup. For an existing checkout, follow the root README instead.

```bash
python -m venv venv
. venv/bin/activate
pip install django
django-admin startproject project .

git config --global user.name 'Your name'
git config --global user.email 'you@example.com'
git config --global init.defaultBranch main
# Configure .gitignore before committing.
git init
git add .
git commit -m 'Initial commit'
git remote add origin REPOSITORY_URL
```
