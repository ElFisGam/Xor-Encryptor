import base64
import sys


def main():

    key = "X"

    # Checks that the number of arguments is correct
    if len(sys.argv) != 2:
        sys.exit("Usage: python name.py file.txt") 

    # Reads the mode to use
    mode = input("Type 'encrypt' or 'decrypt': ")

    # Encryption mode
    if mode == "encrypt":
        # Tries several encodings until the file can be read
        for encod_type in ["utf-8-sig", "utf-16", "latin-1"]:
            try:
                # Opens the file to encrypt and creates a new file for the encrypted text
                with open(sys.argv[1],"r",encoding=encod_type) as file_r,open(f"{sys.argv[1][:-4]}_encrypted.txt","wb") as file_w:
                    for row in file_r:
                        # Encrypts each row into a bytearray
                        cipher_row=encrypt(row.strip(),key)
                        # Encodes the encrypted bytearray to base64 bytes and writes them directly to the file as binary. The file is encoded in utf-8
                        # because the base64 ASCII characters ar a subset of utf-8
                        file_w.write(base64.b64encode(cipher_row)+b'\n')

                break

            except UnicodeError:
                continue

    # Decryption mode
    elif mode == "decrypt":
        # Tries several encodings until the file can be read
        for encod_type in ["utf-8", "utf-16", "latin-1"]:
            try:
                # Opens the file to decrypt and creates a new file for the decrypted text
                with open(sys.argv[1],"r",encoding=encod_type) as file_r,open(f"{sys.argv[1][:-4]}_decrypted.txt","wb") as file_w:
                    for row in file_r:
                        # Reads each line of the text and it decodes from base64
                        base64_line = base64.b64decode(row.strip())
                        # Decrypts the bytearray to get back the original bytes
                        text_row=decrypt(base64_line,key)
                        # Writes the bytes directly into a binary file. The original bytes are encoded in utf-8, so the final file is too.
                        file_w.write(text_row + b"\n")
                break

            except UnicodeError:
                continue
    else:
        sys.exit("Invalid mode")



    
def encrypt(s="",key="") -> bytearray:
    """The function receives a string, transforms it to bytes using utf-8 and then applies Xor to each byte with the key"""
    # Transforms the received text to bytes using utf-8 encoding (1-4 bytes per character)
    clear_text_encoded = s.encode("utf-8")
    ciphertext = bytearray()
    # Takes each byte and performs an XOR operation with the given key
    for i in clear_text_encoded:
        ciphertext.append(i ^ key.encode("utf-8")[0])
    # Returns the encrypted byte sequence
    return ciphertext



def decrypt(byts="",key="") -> bytearray:
    """This function receives a bytearray and applies Xor to each byte to get the original bytes back"""
    newcleartext=bytearray()
    # Takes each byte and makes Xor operation with the given key
    for i in byts:
        newcleartext.append(i ^ key.encode("utf-8")[0])

    return newcleartext








if __name__ == "__main__":
    main()

