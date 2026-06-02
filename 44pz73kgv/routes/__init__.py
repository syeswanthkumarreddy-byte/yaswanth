from flask import Flask
from routes.user_routes import user_bp  
from routes.product_routes import product_bp # 1. Import new product routes

def create_app():
    app = Flask(__name__)
    
    # 2. Both blueprints live side-by-side now!
    app.register_blueprint(user_bp, url_prefix='/api')
    app.register_blueprint(product_bp, url_prefix='/api')
    
    @app.route("/")
    def home():
        return "API is running!"
        
    return app