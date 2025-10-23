from flask import Blueprint

bp= Blueprint('products', __name__)

@bp.get ('/ping')
def ping():
    return {"ok": True, "module": "products", 'message': 'pong!'}