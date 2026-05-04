from auth import autenticar

def test_login_correto():
    assert autenticar("admin", "1234") is True

def test_senha_errada():
    assert autenticar("admin", "9999") is False

def test_usuario_errado():
    assert autenticar("user", "1234") is False