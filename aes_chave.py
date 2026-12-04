import base64

from cryptography.hazmat.primitives.ciphers.aead import AESGCM # AES modo GCM para autenticação, integridade e confidencialidade de dados

chave_bytes = AESGCM.generate_key(bit_length=256)
chave_texto = base64.b64encode(chave_bytes).decode("utf-8")

print(f"AES_KEY= {chave_texto}")