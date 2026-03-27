from osint_terminal.services.instagram import instagram_dorks


def test_instagram_dorks_include_username_and_site_filter() -> None:
    bundle = instagram_dorks("@targetuser")

    assert bundle.topic == "Instagram footprint: @targetuser"
    assert any("site:instagram.com" in q for q in bundle.queries)
    assert any('"targetuser"' in q for q in bundle.queries)
