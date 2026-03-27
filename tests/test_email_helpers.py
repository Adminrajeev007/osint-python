from osint_terminal.services.email import email_dorks, validate_email


def test_validate_email() -> None:
    assert validate_email("alice@example.com")
    assert not validate_email("alice-at-example.com")


def test_email_dorks_contains_target_email() -> None:
    queries = email_dorks("alice@example.com")
    assert any("alice@example.com" in q for q in queries)
