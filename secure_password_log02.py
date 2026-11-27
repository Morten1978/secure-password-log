import os
import secrets
import string
import subprocess
import sys
from datetime import datetime


def generate_password(length=12):
    chars = string.ascii_letters + string.digits + string.punctuation
    return ''.join(secrets.choice(chars) for _ in range(length))


def open_file(filepath):
    if sys.platform == "win32":
        os.startfile(filepath)
    elif sys.platform == "darwin":
        subprocess.run(["open", filepath], check=False)
    else:
        subprocess.run(["xdg-open", filepath], check=False)


def main():
    onedrive_path = os.getenv("OneDrive")
    default_file = "secure_password_log.txt"
    default_path = os.path.join(onedrive_path, default_file) if onedrive_path else default_file

    lang = input("Vælg sprog / Choose language (da/en): ").strip().lower()

    if lang == "da":
        txt_length = "Hvor lang skal adgangskoden være? (Enter = 12): "
        txt_site = "Angiv brugssted (fx eu.com): "
        txt_path = f"Tryk Enter for at gemme i ({default_path}), eller angiv en anden sti: "
        txt_done = "Adgangskode genereret og gemt!"
    else:
        txt_length = "How long should the password be? (Enter = 12): "
        txt_site = "Enter usage site (e.g., eu.com): "
        txt_path = f"Press Enter to save in ({default_path}), or enter another path: "
        txt_done = "Password generated and saved!"

    raw_length = input(txt_length).strip()
    length = int(raw_length) if raw_length.isdigit() and int(raw_length) > 0 else 12

    brugssted = input(txt_site).strip()
    gem_sti = input(txt_path).strip() or default_path

    folder = os.path.dirname(gem_sti)
    if folder and not os.path.exists(folder):
        os.makedirs(folder)

    pwd = generate_password(length=length)
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    line = f"date: {timestamp} | password: {pwd} | brugssted: {brugssted}"
    print(line)

    with open(gem_sti, "a", encoding="utf-8") as f:
        f.write(line + "\n")

    open_file(gem_sti)
    print(txt_done)


if __name__ == "__main__":
    main()