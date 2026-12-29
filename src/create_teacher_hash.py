"""Generate a PBKDF2 password hash for the local teacher credentials file."""

from getpass import getpass

from app import hash_teacher_password


def main() -> None:
    password = getpass("Teacher password: ")
    confirmation = getpass("Confirm password: ")
    if password != confirmation:
        raise SystemExit("Passwords do not match.")
    if not password:
        raise SystemExit("Password cannot be empty.")
    print(hash_teacher_password(password))


if __name__ == "__main__":
    main()
