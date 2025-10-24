```python
# Rota para chat com histórico (mais avançado)
@app.post("/chat/historico")
def conversar_com_historico(mensagens: list[dict]):
    """
    Envie o histórico completo da conversa
    Formato: [
        {"role": "user", "content": "Olá"},
        {"role": "assistant", "content": "Oi! Como posso ajudar?"},
        {"role": "user", "content": "Me conte uma piada"}
    ]
    """
    try:
        resposta = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=mensagens,
            temperature=0.7
        )

        return {
            "resposta": resposta.choices[0].message.content
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erro: {str(e)}")
```
