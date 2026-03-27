from osint_terminal.services.phone import lookup_phone


def test_lookup_phone_returns_expected_keys() -> None:
    result = lookup_phone("+14155552671", default_region="US")

    expected = {
        "input",
        "e164",
        "international",
        "possible",
        "valid",
        "country",
        "carrier",
        "timezones",
    }
    assert expected.issubset(result.keys())
