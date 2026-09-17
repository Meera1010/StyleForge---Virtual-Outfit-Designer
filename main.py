import os
from app import create_app

app = create_app(os.environ.get('FLASK_ENV', 'development'))

if __name__ == '__main__':
    print("StyleForge Virtual Outfit Designer SaaS starting on http://127.0.0.1:5051")
    app.run(host='127.0.0.1', port=5051, debug=True)
