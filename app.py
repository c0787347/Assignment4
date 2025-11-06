import os
from flask import Flask, Response

app = Flask(__name__)

@app.route('/')
def home():
    message = os.getenv('APP_MESSAGE', 'No message set')
    return Response(message, mimetype='text/plain')

@app.route('/health')
def health():
    status = os.getenv('APP_HEALTH', 'Unknown')
    return Response(status, mimetype='text/plain')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=int(os.getenv('PORT', 5000)), debug=True)
