# The Vigenère Cipher

The Vigenère cipher is a polyalphabetic substitution cipher that uses a **keyword** to determine a different shift for each plaintext letter. Unlike the Caesar cipher, which applies a single fixed shift, the Vigenère cipher cycles through multiple shifts based on the keyword, making it resistant to simple frequency analysis.

# Encryption and Decryption

Let the plaintext be a sequence of letters $P = P_1 P_2 \dots P_n$ and the keyword $K$ of length $m$.  
Generate a key sequence $S = S_1 S_2 \dots S_n$ by repeating $K$ as many times as needed:

$$ S_i = K_{(i \bmod m)} \quad\text{(with $K_0$ corresponding to the first letter)} $$

Convert each letter to a number $(A=0, B=1, \dots, Z=25)$. Then:

- **Encryption**:  
  $$ C_i = (P_i + S_i) \bmod 26 $$
- **Decryption**:  
  $$ P_i = (C_i - S_i) \bmod 26 $$

Non‑alphabetic characters are left unchanged and do **not** consume the key sequence.

# Example

**Keyword**: `VIGENERE`   ($m=8$)  
**Plaintext**: `CAESARCIPHERISNOTGOOD`

Convert each letter of the keyword to a shift value:

| Letter | V | I | G | E | N | E | R | E |
|--------|---|---|---|---|---|---|---|---|
| Value  |21 | 8 | 6 | 4 |13 | 4 |17 | 4 |

The key sequence $S$ of length 21 is obtained by repeating `VIGENERE`:
`V I G E N E R E V I G E N E R E V I G E N`

The encryption process is then $C_i = (P_i + S_i) \bmod 26$:

| $i$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 |
|-----|---|---|---|---|---|---|---|---|---|---|----|----|----|----|----|----|----|----|----|----|----|
| $P_i$ | C | A | E | S | A | R | C | I | P | H | E | R | I | S | N | O | T | G | O | O | D |
| $S_i$ | V | I | G | E | N | E | R | E | V | I | G | E | N | E | R | E | V | I | G | E | N |
| $C_i$ | X | I | K | W | N | V | T | M | K | P | K | V | V | W | E | S | O | O | U | S | Q |

**Ciphertext**: `XIKWNVTMKPKVVWESOOUSQ`

# Security

Although the Vigenère cipher was once known as *le chiffre indéchiffrable*, it is **insecure** by modern standards. The weakness comes from the periodic reuse of the keyword.

Because the same key letter encrypts every $m$‑th plaintext letter, the ciphertext can be split into $m$ independent groups, each behaving like a Caesar cipher.

- **Kasiski examination** finds repeated fragments in the ciphertext, the distance between them is often a multiple of the keyword length.
- **Friedman test** (index of coincidence) helps estimate $m$ by comparing the probability of two randomly chosen letters being equal.

Once $m$ is discovered, a separate frequency analysis on each group recovers all shifts, yielding the entire keyword and the original plaintext.