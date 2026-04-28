# -*- coding: utf-8 -*-
"""
==================================
凱撒密碼 Caesar Cipher
==================================
"""

import sys

# ============================================================
# 凱撒密碼核心：對單一字母進行位移
# Caesar Cipher core: shift a single character
# ============================================================
def shift_char(char, shift):
    """
    位移一個字母，保留大小寫，非字母則原樣返回。
    Shift a letter, preserving case. Non-letters are returned unchanged.
    
    參數 Args:
        char (str): 一個字元 / a single character
        shift (int): 位移量 (0–25) / shift amount
    
    回傳 Returns:
        str: 位移後的字元 / the shifted character
    """
    if char.isupper():
        # 大寫字母處理 / Handle uppercase letters
        return chr(((ord(char) - ord('A') + shift) % 26) + ord('A'))
    elif char.islower():
        # 小寫字母處理 / Handle lowercase letters
        return chr(((ord(char) - ord('a') + shift) % 26) + ord('a'))
    else:
        # 非字母保持不變 / Non-alphabetic characters remain unchanged
        return char

# ============================================================
# 加密功能：明文 + 位移 → 密文
# Encryption: plaintext + shift → ciphertext
# ============================================================
def encrypt(plaintext, shift):
    """
    對整段明文進行凱撒加密。
    Encrypt the whole plaintext using Caesar Cipher.
    
    參數 (Args):
        plaintext (str): 原始訊息 / the message to encrypt
        shift (int): 位移量 (0–25) / shift for encryption
    
    回傳 (Returns):
        str: 加密後的密文 / the encrypted ciphertext
    """
    result = []
    for char in plaintext:
        result.append(shift_char(char, shift))
    return ''.join(result)

# ============================================================
# 解密功能：密文 + 位移 → 明文
# Decryption: ciphertext + shift → plaintext
# ============================================================
def decrypt(ciphertext, shift):
    """
    對密文進行凱撒解密 (與加密相反的方向位移)。
    Decrypt the ciphertext by shifting in the reverse direction.
    
    參數 (Args):
        ciphertext (str): 密文 / the text to decrypt
        shift (int): 加密時使用的位移量 / the shift used for encryption
    
    回傳 (Returns):
        str: 解密後的明文 / the decrypted plaintext
    """
    # 解密等於反向位移 / Decryption is shifting by (26 - shift) mod 26
    return encrypt(ciphertext, (26 - shift) % 26)

# ============================================================
# 暴力破解：列出所有位移的結果
# Brute-force: list all possible shift results
# ============================================================
def brute_force(ciphertext):
    """
    嘗試所有可能的位移 (0–25)，並印出每個結果。
    Try every possible shift (0–25) and print the results.
    
    參數 (Args):
        ciphertext (str): 欲破解的密文 / the ciphertext to crack
    """
    print("\n--- 暴力破解結果 (Brute-force Results) ---")
    for shift in range(26):
        plain = decrypt(ciphertext, shift)
        print(f"位移 (Shift) {shift:2d}: {plain}")
    print("--- 結束 (End) ---\n")

def get_shift():
    while True:
        raw = input("請輸入位移值 (0-25) / Enter shift value (0-25): ").strip()
        if not raw:
            print("[錯誤/Error] 輸入不能為空 / Input cannot be empty.")
            continue
        try:
            shift = int(raw)
            if 0 <= shift <= 25:
                return shift
            else:
                print("[錯誤/Error] 位移值必須在 0 到 25 之間 / Shift must be between 0 and 25.")
        except ValueError:
            print("[錯誤/Error] 請輸入整數 / Please enter an integer.")

def main():
    menu = """
========================================
  凱撒密碼 Caesar Cipher
========================================
  1. 加密 Encrypt
  2. 解密 Decrypt
  3. 暴力破解 Brute-force
  4. 離開 Exit
========================================
"""
    while True:
        print(menu)
        choice = input("請選擇功能 (1-4) / Choose an option (1-4): ").strip()
        
        if choice == '1':
            # 加密 / Encrypt
            plaintext = input("請輸入明文 / Enter plaintext: ")
            shift = get_shift()
            ciphertext = encrypt(plaintext, shift)
            print(f"密文 (Ciphertext): {ciphertext}\n")
            
        elif choice == '2':
            # 解密 / Decrypt
            ciphertext = input("請輸入密文 / Enter ciphertext: ")
            shift = get_shift()
            plaintext = decrypt(ciphertext, shift)
            print(f"明文 (Plaintext): {plaintext}\n")
            
        elif choice == '3':
            # 暴力破解 / Brute-force
            ciphertext = input("請輸入密文 / Enter ciphertext: ")
            brute_force(ciphertext)
            
        elif choice == '4':
            # 離開 / Exit
            print("再見 (Goodbye)!")
            sys.exit(0)
        else:
            print("[錯誤/Error] 請輸入 1, 2, 3 或 4 / Please enter 1, 2, 3 or 4.")

# 程式進入點
if __name__ == "__main__":
    main()