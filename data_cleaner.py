import json


def clean_user_records(raw_records):
    """Cleans raw user dictionaries, removes duplicates, and filters invalid emails."""
    cleaned = []
    seen_emails = set()

    for record in raw_records:
        name = record.get("name", "").strip().title()
        email = record.get("email", "").strip().lower()

        # Skip records missing a name or valid email format
        if not name or "@" not in email or "." not in email:
            continue

        # Skip duplicate emails
        if email in seen_emails:
            continue

        seen_emails.add(email)
        cleaned.append({"name": name, "email": email})

    return cleaned


if __name__ == "__main__":
    messy_data = [
        {"name": "  alice smith ", "email": "ALICE@Example.com "},
        {"name": "bob jones", "email": "invalid-email"},
        {"name": "Alice Smith", "email": "alice@example.com"},
        {"name": "", "email": "noname@example.com"},
        {"name": " charlie brown", "email": "Charlie@Domain.org"},
    ]

    valid_users = clean_user_records(messy_data)

    with open("clean_users.json", "w", encoding="utf-8") as file:
        json.dump(valid_users, file, indent=2)

    print(f"Processed {len(messy_data)} records -> Saved {len(valid_users)} valid users.")
