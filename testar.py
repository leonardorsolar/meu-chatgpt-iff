import requests

# URL da sua API
url = "http://localhost:8000/chat"

# Enviar mensagem
resposta = requests.post(url, json={
    "mensagem": "Olá! Me conte uma curiosidade sobre Python"
})

# Mostrar resultado
print("🤖 Resposta do ChatGPT:")
print(resposta.json()["resposta"])