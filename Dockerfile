# 1. Partir d'une image officielle qui contient déjà Python 3.14
FROM python:3.14-slim

# 2. Se placer dans un dossier de travail à l'intérieur du conteneur
WORKDIR /app

# 3. Copier la liste des bibliothèques, puis les installer
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 4. Copier le code de l'application et la base
COPY main.py analyse.py boutique.db ./
COPY front ./front

# 5. La commande lancée au démarrage du conteneur
CMD ["fastapi", "run", "main.py", "--port", "8000"]