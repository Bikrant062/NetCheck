import project


#Test DNS Lookup
def test_dns_lookup():
    ip_address=project.dns_lookup("google.com")
    assert ip_address is not None

    ip_address = project.dns_lookup("invalid.example")
    assert ip_address is None

    ip_address = project.dns_lookup("")
    assert ip_address is None


#Test Internet Connection
def test_check_connection():
    message, color = project.check_connection()

    assert "Internet connection is available" in message
    assert color == "green"


#Test Local IP Information
def test_local_ip_info():
    message, color = project.local_ip_info()

    assert "Hostname:" in message
    assert "Local IP:" in message
    assert color=="green"
