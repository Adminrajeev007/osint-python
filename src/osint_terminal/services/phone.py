from __future__ import annotations

import phonenumbers
from phonenumbers import carrier, geocoder, timezone


def lookup_phone(raw_phone: str, default_region: str = "IN") -> dict[str, str | bool | list[str]]:
    parsed = phonenumbers.parse(raw_phone, default_region)
    valid = phonenumbers.is_valid_number(parsed)

    return {
        "input": raw_phone,
        "e164": phonenumbers.format_number(parsed, phonenumbers.PhoneNumberFormat.E164),
        "international": phonenumbers.format_number(parsed, phonenumbers.PhoneNumberFormat.INTERNATIONAL),
        "possible": phonenumbers.is_possible_number(parsed),
        "valid": valid,
        "country": geocoder.description_for_number(parsed, "en") or "Unknown",
        "carrier": carrier.name_for_number(parsed, "en") or "Unknown",
        "timezones": list(timezone.time_zones_for_number(parsed)),
    }
