import sys
from pathlib import Path
import re


def main():

    # Checks that the number of arguments is correct
    if len(sys.argv) != 2:
        sys.exit("Usage: python name.py file")
    # Gets file path
    p = Path(sys.argv[1])

    # Asks for the key until a non-empty one is given
    while True:
        key = input("Type the key: ")
        if key == "":
            print("Please type a key")
            continue
        key = key.encode("utf-8")
        break

    # New name for the processed file
    if re.search(r"^encrypted_", p.stem):
        new_name = re.sub(r"^encrypted_", "", p.stem)
    else:
        new_name = f"encrypted_{p.stem}"

    try:
        # Opens the file to encrypt and creates the output file
        with open(p, "rb") as file_r, open(p.with_stem(new_name), "wb") as file_w:
            # Reads all the data as bytes
            data = file_r.read()
            # Encrypts/decrypts the data
            file_w.write(apply_xor(data, key))
    except FileNotFoundError:
        sys.exit("File not found")
    except PermissionError:
        sys.exit("File is a directory or you have no permission to modify it")


def apply_xor(data: bytes, key: bytes) -> bytearray:
    """This function receives the bytes, and applies xor with the key. If the key is shorter than the file, the key repeats."""
    ciphertext = bytearray()

    for index, element in enumerate(data):
        ciphertext.append(element ^ key[index % len(key)])

    return ciphertext


if __name__ == "__main__":
    main()
