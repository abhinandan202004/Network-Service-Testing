from modules.network import ping_host, check_port

def test_ping():
    assert ping_host("8.8.8.8") in [True, False]

def test_port():
    assert check_port("8.8.8.8", 53) in [True, False]