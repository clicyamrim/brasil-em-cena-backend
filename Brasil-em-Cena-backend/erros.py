def mensagem_do_erro(erro: dict) -> str:
    """Transforma um erro de validação do Pydantic em uma frase em português.

    O front mostra o campo "erro" da resposta, então ele precisa ser legível.
    """
    # loc vem como ("body", "campo"): descartamos o "body"
    campo = ".".join(str(parte) for parte in erro["loc"][1:]) or "corpo"
    tipo = erro["type"]
    contexto = erro.get("ctx") or {}

    if tipo == "missing":
        return f"O campo '{campo}' é obrigatório."
    if tipo == "string_too_short":
        minimo = contexto.get("min_length", 1)
        if minimo == 1:
            return f"O campo '{campo}' não pode ficar vazio."
        return f"O campo '{campo}' deve ter pelo menos {minimo} caracteres."
    if tipo == "string_too_long":
        return f"O campo '{campo}' deve ter no máximo {contexto.get('max_length')} caracteres."
    if tipo == "value_error":
        # mensagens escritas por nós nos validadores do schemas.py
        return str(erro["msg"]).removeprefix("Value error, ")
    if tipo == "string_pattern_mismatch":
        return f"O campo '{campo}' deve ter só letras minúsculas, números e hífens (ex.: vidas-secas)."
    if tipo in ("greater_than_equal", "less_than_equal"):
        return f"O campo '{campo}' está fora do limite permitido."
    if tipo == "literal_error":
        return f"O campo '{campo}' tem um valor que não é permitido."
    if tipo.endswith("_type") or tipo.endswith("_parsing"):
        return f"O campo '{campo}' tem um valor inválido."
    return "Dados inválidos."
