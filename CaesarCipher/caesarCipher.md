# What is the Caesar Cipher?

The Caesar cipher is one of the earliest and simplest substitution ciphers, named after Julius Caesar, who reportedly used it in military communications. Its principle is straightforward: each letter in the plaintext is shifted by a fixed amount (the key) down the alphabet. For example, with a shift of 3, A becomes D, B becomes E, and Z wraps around to C.

# Encryption and Decryption

- **Encryption**: For each letter in the plaintext, replace it with the letter that comes `shift` positions later in the alphabet. Non‑letter characters (spaces, punctuation) remain unchanged.
- **Decryption**: If the shift amount is known, simply shift each letter of the ciphertext backward by the same amount. Decryption is equivalent to encrypting with the negative shift.

# Example

Shift = 7  
Plaintext: `Caesar Cipher is very good`  
Ciphertext: `Jhlzhy Jpwoly pz clyf nvvk`

# Security

In modern days, the Caesar cipher is **completely insecure**. Its key space consists of only 25 possible shifts (1–25). An attacker can easily **brute‑force** the cipher by trying all shifts until a meaningful plaintext emerges.