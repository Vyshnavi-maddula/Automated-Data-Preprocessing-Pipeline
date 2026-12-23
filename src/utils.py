def print_header(title):
    print("\n" + "=" * 60)
    print(title.center(60))
    print("=" * 60)


def print_success(message):
    print(f"✔ {message}")


def print_warning(message):
    print(f"⚠ {message}")


def print_error(message):
    print(f"✖ {message}")


def print_line():
    print("-" * 60)