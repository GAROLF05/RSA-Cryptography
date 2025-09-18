# Discrete Mathematics Theory in This RSA Program

This RSA cryptography program is deeply rooted in several key concepts from discrete mathematics and number theory. Here’s an overview of the main theoretical ideas involved:

## 1. Prime Numbers
- **Definition**: A prime number is a natural number greater than 1 that has no positive divisors other than 1 and itself.
- **Role in RSA**: The security of RSA relies on the difficulty of factoring the product of two large primes. The program generates or checks for prime numbers to use as the basis for key generation.

## 2. Modular Arithmetic
- **Definition**: Modular arithmetic deals with integers and a modulus, focusing on the remainder after division.
- **Role in RSA**: All encryption and decryption operations are performed modulo `m = p * q`. The use of modular exponentiation (e.g., `pow(message, k, m)`) is central to RSA.

## 3. Euler’s Totient Function (φ)
- **Definition**: For a positive integer `n`, φ(n) is the number of integers less than `n` that are coprime to `n`.
- **Role in RSA**: For two primes `p` and `q`, φ(m) = (p-1)*(q-1). This value is used to select the encryption exponent and compute the decryption exponent.

## 4. Greatest Common Divisor (GCD) and Coprimality
- **Definition**: The GCD of two numbers is the largest integer that divides both. Two numbers are coprime if their GCD is 1.
- **Role in RSA**: The encryption exponent `k` is chosen such that it is coprime to φ(m), ensuring the existence of a modular inverse.

## 5. Modular Inverse
- **Definition**: The modular inverse of `a` modulo `n` is a number `b` such that (a * b) ≡ 1 (mod n).
- **Role in RSA**: The decryption exponent `e` is the modular inverse of `k` modulo φ(m). This allows decryption to reverse the encryption process.

## 6. Exponentiation and Inverse Operations
- **Encryption**: `cipher = message^k mod m`
- **Decryption**: `message = cipher^e mod m`
- **Theory**: By Euler’s theorem, if `message` is coprime to `m`, then `message^(k*e) ≡ message (mod m)`, ensuring that decryption recovers the original message.

## 7. Integer Encoding and Block Handling
- **UTF-8 Encoding**: Text is converted to integers for encryption, using character codes and block splitting.
- **Block Padding**: Ensures that each block fits within the modulus and can be uniquely decoded.

## 8. Computational Hardness
- **Factoring Problem**: The security of RSA is based on the assumption that factoring a large integer (the product of two large primes) is computationally infeasible.

---

**Summary Table**

| Concept                | Where Used in Program                | Mathematical Principle                |
|------------------------|--------------------------------------|---------------------------------------|
| Prime Numbers          | Key generation, primality testing    | Number theory                         |
| Modular Arithmetic     | Encryption, decryption               | Congruence, modular exponentiation    |
| Euler’s Totient (φ)    | Key generation                       | Euler’s theorem                       |
| GCD/Coprimality        | Choosing encryption exponent         | Coprime numbers, Euclidean algorithm  |
| Modular Inverse        | Computing decryption exponent        | Extended Euclidean algorithm          |
| Exponentiation         | Encrypt/decrypt operations           | Modular exponentiation                |
| Integer Encoding       | Message conversion                   | Number representation                 |

---

This program is a practical application of these discrete math concepts, showing how abstract mathematical ideas are used to build real-world cryptographic systems.
