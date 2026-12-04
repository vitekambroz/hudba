# Katalog hudebníků a písní (Django)

Webová aplikace v Djangu pro evidenci hudebníků a jejich písní (vazba 1:N).

## Postup spuštění

1. Klonování repozitáře:
   ```bash
   git clone <URL_REPOZITARE>
   cd hudba
   ```
2. Vytvoření a aktivace virtuálního prostředí:
   ```bash
   python -m venv venv
   source venv/bin/activate  # na Windows: venv\Scripts\activate
   ```
3. Instalace závislostí:
   ```bash
   pip install -r requirements.txt
   ```
4. Provedení migrací a spuštění serveru:
   ```bash
   python manage.py migrate
   python manage.py runserver
   ```
