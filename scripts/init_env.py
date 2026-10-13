"""Genera configuración local privada; nunca sobrescribe un .env existente."""
import secrets
from pathlib import Path

root = Path(__file__).resolve().parents[1]
text = (root / '.env.example').read_text()
while 'REEMPLAZAR_POR_UN_SECRETO_ALEATORIO' in text:
    text = text.replace('REEMPLAZAR_POR_UN_SECRETO_ALEATORIO', secrets.token_hex(32), 1)
with (root / '.env').open('x') as target:
    target.write(text)
(root / '.env').chmod(0o600)
print('.env creado. Ajusta los hosts y la base de datos antes del despliegue.')
