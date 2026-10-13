"""Prueba HTTP real; realiza una compra MOCK del libro demo (descuenta 1)."""
import json
import sys
from urllib.request import Request, urlopen
from urllib.error import HTTPError

base = sys.argv[1].rstrip('/') if len(sys.argv) > 1 else 'http://127.0.0.1:8000'
def call(path, data=None):
    req = Request(base + path, data=json.dumps(data).encode() if data is not None else None,
                  headers={'Accept': 'application/json', 'Content-Type': 'application/json'})
    try:
        with urlopen(req, timeout=20) as response:
            return response.status, json.load(response)
    except HTTPError as response:
        return response.code, json.load(response)

code, status = call('/api/v1/comprar/')
assert code == 200 and status['estado'] == 'disponible', (code, status)
code, books = call('/api/v1/libros/')
assert code == 200
book = next(b for b in books if b['titulo'] == 'Clean Code en Python')
assert book['stock_actual'] > 0
code, result = call('/api/v1/comprar/', {'libro_id': book['id'], 'direccion_envio': 'Direccion ficticia del laboratorio'})
assert code == 201, (code, result)
_, updated = call('/api/v1/libros/')
stock = next(b['stock_actual'] for b in updated if b['id'] == book['id'])
assert stock == book['stock_actual'] - 1
code, invalid = call('/api/v1/comprar/', {})
assert code == 400, (code, invalid)
code, legacy = call('/tienda/api/v1/comprar/')
assert code == 200
print(json.dumps({'base_url': base, 'GET': 200, 'POST_compra': 201,
                  'POST_invalido': 400, 'ruta_anterior': 200,
                  'stock_antes': book['stock_actual'], 'stock_despues': stock,
                  'respuesta_compra': result}, indent=2, ensure_ascii=False))
