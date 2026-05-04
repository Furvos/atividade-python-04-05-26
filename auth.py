# já a função de autenticação tem um erro lógico no operador de comparação
# da senha. os erros no pytest confirmam o comportamento e a mudança é muito simples.

# o original:
def autenticar(usuario, senha):
    if usuario == "admin" and senha != "1234":
        return True
    return False

print(autenticar("admin", "99999"))

# o operador correto:
def autenticar_corrigido(usuario, senha):
    if usuario == "admin" and senha == "1234":
        return True
    return False

print(autenticar_corrigido("admin", "1234"))