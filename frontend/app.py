import requests
from flask import Flask

app = Flask(__name__)

BACKEND_URL = "http://backend:5000"  # Kubernetes service name

@app.route('/')
def proxy():
    try:
        response = requests.get(BACKEND_URL)
        return f"Frontend received: {response.text}"
    except Exception as e:
        return f"Error contacting backend: {str(e)}\n"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8000)
