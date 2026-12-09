# XOR Encryptor

A simple demonstration of XOR encryption written in Python.

> ⚠️ **Disclaimer:** This project was made purely for learning purposes. It is **not** meant to be used to securely encrypt files.

## How XOR works

XOR (exclusive OR) is a bitwise logical operation that follows this truth table:

| A | B | A ⊕ B |
|:-:|:-:|:-----:|
| 0 | 0 |   0   |
| 0 | 1 |   1   |
| 1 | 0 |   1   |
| 1 | 1 |   0   |

The output is `1` only when the two input bits are different.

### The key property

If we apply XOR between a set of bits $A$ and a fixed sequence of bits called the **key** $K$, we can recover the original data by applying XOR again with the same key:

$$
(A \oplus K) \oplus K = A
$$

This works because XOR is associative, any value XOR-ed with itself is zero ($K \oplus K = 0$), and any value XOR-ed with zero stays the same ($A \oplus 0 = A$).

**Example with one byte:**

```
Data         01001000   ('H')
Key        ⊕ 01011000   ('X')
           ----------
Encrypted    00010000
Key        ⊕ 01011000
           ----------
Decrypted    01001000   ('H')
```

This makes XOR a simple and fast encryption method to implement: **the same operation is used to encrypt and to decrypt.**

## Limitations

The problem with this method is that a short key can be discovered relatively easily from the encrypted file. When the key is shorter than the data, it repeats, which leaves patterns that can be exploited, for example:

- **Brute force:** a 1-byte key has only 256 possible values.
- **Frequency analysis:** common bytes in the original data (such as spaces in text) reveal the key.
- **Known plaintext:** most file formats start with fixed "magic bytes" (PNG, PDF, ZIP…). XOR-ing the encrypted header with these known bytes reveals the key directly.

To make the encryption truly strong, the key would have to be random, as long as the original file and never reused (a *one-time pad*). This brings other problems, like how to securely store and share a key as large as the file itself.

Even so, as a teaching and practice tool to understand how files work at the byte level, it is quite useful.

## Usage

**Requirements:** Python 3.9 or newer. No external libraries needed.

```bash
python Xor_encryptor.py <file>
```

- `<file>` can be a file name or a path to a file of **any type** (text, images, PDFs, etc.).
- The program will ask for a key.
- The processed file is saved in the same folder as the original.

### Encrypting

```bash
python Xor_encryptor.py photo.png
Type the key: mysecret
```

Output: `encrypted_photo.png`

### Decrypting

Run the program again on the encrypted file, using **the same key**:

```bash
python Xor_encryptor.py encrypted_photo.png
Type the key: mysecret
```

Output: `photo.png`, identical to the original.

## What I learned

- Working with files in binary mode and handling data as bytes.
- How bitwise operations work and why XOR is reversible.
- Why a repeating key makes XOR encryption weak.

## License

See the [LICENSE](LICENSE) file for details.