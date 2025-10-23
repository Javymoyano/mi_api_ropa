from flask import Flask

def create_app():
    app= Flask (__name__ )
    
    
    # importamos el blueprint de products
    from.routes.products import bp as products_bp
    
    # registramos el blueprint
    app.register_blueprint(products_bp, url_prefix='/products')
    return app
    
