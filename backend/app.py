from flask import Flask
from flask_cors import CORS
from routes.chat_routes import chat_bp
from utils.logger import setup_logger
from utils.config import load_config

app = Flask(__name__)
CORS(app)

load_config()

logger = setup_logger()

app.register_blueprint(chat_bp, url_prefix='/api')

@app.route('/')
def health_check():
    logger.info('Health check requested')
    return {'status': 'healthy'}, 200

if __name__ == '__main__':
    app.run(debug=True)