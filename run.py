import os
from app import create_app

# Déterminer l'environnement
env = os.getenv('FLASK_ENV', 'development')
app = create_app(env)

if __name__ == '__main__':
    # En développement local
    app.run(debug=True)
else:
    # En production (Render, Heroku, etc.)
    # Gunicorn utilisera directement l'objet app
    pass
