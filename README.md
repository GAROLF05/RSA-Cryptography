# RSA Cryptography Portal

This project is a Python implementation of the RSA cryptosystem, designed as an interactive command-line portal for encryption, decryption, and key generation. It is intended for educational purposes, demonstrating the mathematical principles and practical steps behind RSA encryption and decryption.

## Features

- **Prime Checking & Generation**: Functions to check if a number is prime and to generate random prime numbers of a specified bit length.
- **Key Generation**: Generate RSA public and private keys either by providing your own primes or letting the system generate them.
- **Encryption**: Encrypt messages using a public key. Messages are converted to UTF-8 integer blocks before encryption.
- **Decryption**: Decrypt messages using a private key. Decrypted integer blocks are converted back to readable text.
- **Block Handling**: Messages are split into blocks for encryption/decryption, with careful handling of padding and conversion.
- **Interactive Menu**: A user-friendly menu guides you through encryption, decryption, and key setup options.

## How It Works

1. **Key Generation**
   - The user can either input two prime numbers or let the system generate them.
   - The program computes the modulus `m = p * q`, the totient `phi(m)`, and selects a random encryption exponent `k` coprime to `phi(m)`.
   - The decryption exponent `e` is calculated as the modular inverse of `k` modulo `phi(m)`.
   - The public key is `(m, k)`, and the private key is `(p, q, e)`.

2. **Encryption**
   - The message is converted to a string of UTF-8 integer values (with an offset for padding).
   - The string is split into blocks of a user-specified length.
   - Each block is encrypted using the public key.

3. **Decryption**
   - The encrypted integer blocks are decrypted using the private key.
   - The decrypted blocks are reassembled and converted back to text.

## Theory involved behind : Public Key Cryptography
1. **Chosing the public key**
   - Pick two large primes (p,q). Then compute phi(m) where m = p * q ==> phi(m) = phi(p-1)*phi(q-1)
   - Pick a random number k that is relatively prime to phi(m) so find k such that gcd(k, phi(m)) = 1
   - Public key : (k,m)

2. **Encrypt using (k,m)**
   - Use s = len(m) - 1 to break the message into strings of s chars based on ASCII number representation
   - Perform x^k (mod m) where x is each substring of length s, then put it all in an array

3. **Decrypt using (p,q,e)**
   - e represents the modular inverse of k mod phi(m), so essentially just reversing the process
   - Do this for every blocks of integers

4. **String message**
   - Finally, decrypt by using the block length from len(m) - 1 and pad the elements with 0 in front if they're missing anything
   - Then ASCII convert them into strings...

## Usage

1. **Run the Program**
   ```powershell
   python cryptography.py
   ```
2. **Follow the Menu**
   - **Option 1**: Encrypt a message with a known public key.
   - **Option 2**: Decrypt a message with a known private key.
   - **Option 3**: Generate RSA keys (either by providing your own primes or letting the system choose).
   - **Option 4**: Quit the portal.

## Example

- Generate keys, encrypt a message, and decrypt it to see the full RSA workflow in action.
- The program will guide you through each step, validating your input and explaining errors if they occur.

## Educational Notes

- This implementation is for learning and demonstration only. It is **not secure for real-world cryptography** due to the use of small primes and lack of cryptographic padding.
- The code is heavily commented to explain each step and mathematical operation.

## Requirements

- Python 3.x
- No external dependencies (uses only standard library modules: `math`, `random`)

## Author

Nameer Hanif
MAT-LCT Topics in Advanced Mathematics
Project: RSA

---

Feel free to explore, modify, and learn from this code!
