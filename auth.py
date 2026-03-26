from fastapi import Header, HTTPException
from config import API_KEY


API_KEY_CREDITS = {
    API_KEY: 5
}


def estimate_tokens(prompt: str) -> int:
    if not prompt:
        return 0
    return max(1, len(prompt) // 4) 


def verify_api_key(prompt: str, x_api_key: str = Header(...)):
    if x_api_key not in API_KEY_CREDITS:
        raise HTTPException(status_code=401, detail="API key inválida")

    
    tokens = estimate_tokens(prompt)

    
    if API_KEY_CREDITS[x_api_key] < tokens:
        raise HTTPException(status_code=403, detail="No tienes suficientes créditos")

    
    API_KEY_CREDITS[x_api_key] -= tokens

    remaining = API_KEY_CREDITS[x_api_key]
    print(f"[LOG] User: {x_api_key} | Tokens usados: {tokens} | Créditos restantes: {remaining}")

    return x_api_key