# -*- coding: utf-8 -*-
"""
==================================
維吉尼亞密碼 Vigenère Cipher
==================================
"""

import sys

# ============================================================
# 維吉尼亞密碼核心：根據金鑰字母位移單一字元
# Vigenère core: shift a single character by a key letter
# ============================================================
def _shift_char(char, key_char, encrypt=True):
	"""
	使用金鑰字母對單一字元進行位移，保留大小寫，非字母則原樣返回。
	Shift a single character using a key letter. Preserve case; non-letters unchanged.

	參數 Args:
		char (str): 一個字元 / a single character
		key_char (str): 金鑰的對應字母 (A–Z or a–z) / corresponding key letter
		encrypt (bool): True 表示加密 (向前位移) / True => encrypt (shift forward)

	回傳 Returns:
		str: 位移後的字元 / the shifted character
	"""
	if not char.isalpha():
		return char

	shift = ord(key_char.lower()) - ord('a')
	if char.isupper():
		base = ord('A')
	else:
		base = ord('a')

	if encrypt:
		return chr((ord(char) - base + shift) % 26 + base)
	else:
		return chr((ord(char) - base - shift) % 26 + base)


# ============================================================
# 加密：明文 + 金鑰 → 密文
# Encryption: plaintext + key → ciphertext
# ============================================================
def encrypt(plaintext, key):
	"""
	使用維吉尼亞密碼加密整段明文。

	金鑰中的非字母會被忽略；遇到非字母字元時，密文保留原字元，且金鑰對齊會跳過該字元。
	Non-letter characters in the key are ignored. When plaintext contains non-letters,
	they are copied unchanged and the key alignment skips them.

	參數 Args:
		plaintext (str): 原始訊息 / message to encrypt
		key (str): 金鑰，至少包含一個字母 / key (must contain at least one letter)

	回傳 Returns:
		str: 加密後的密文 / ciphertext
	"""
	if not key or not any(c.isalpha() for c in key):
		raise ValueError("Key must contain at least one alphabetic character")

	key_letters = [c for c in key if c.isalpha()]
	result = []
	key_index = 0
	key_len = len(key_letters)

	for ch in plaintext:
		if ch.isalpha():
			k = key_letters[key_index % key_len]
			result.append(_shift_char(ch, k, encrypt=True))
			key_index += 1
		else:
			result.append(ch)

	return ''.join(result)

def brute_force(ciphertext, max_key_len=3, alphabet='abcdefghijklmnopqrstuvwxyz'):
	"""
	嘗試所有可能的英文字母金鑰，金鑰長度從 1 到 max_key_len。
	注意：組合數量呈指數成長，max_key_len 超過 6 時可能非常耗時。

	參數 Args:
		ciphertext (str): 欲破解的密文 / ciphertext to crack
		max_key_len (int): 嘗試的最大金鑰長度（預設 3）/ maximum key length to try
		alphabet (str): 用於組合的字母表（預設小寫 a-z）
	"""
	import itertools, time
	if max_key_len < 1:
		print("[錯誤/Error] 最大金鑰長度必須 >= 1 / max_key_len must be >= 1")
		return

	print("\n--- 暴力破解結果 / Brute-force Results ---")
	start = time.time()
	tried = 0
	for k_len in range(1, max_key_len + 1):
		for tpl in itertools.product(alphabet, repeat=k_len):
			key = ''.join(tpl)
			plain = decrypt(ciphertext, key)
			print(f"Key {key}: {plain}")
			tried += 1
	end = time.time()
	print(f"--- Finished. Tried {tried} keys in {end - start:.2f}s ---\n")


# ============================================================
# 解密：密文 + 金鑰 → 明文
# Decryption: ciphertext + key → plaintext
# ============================================================
def decrypt(ciphertext, key):
	"""
	使用維吉尼亞密碼解密整段密文。

	參數 Args:
		ciphertext (str): 密文 / text to decrypt
		key (str): 加密時使用的金鑰 / the key used for encryption

	回傳 Returns:
		str: 解密後的明文 / plaintext
	"""
	if not key or not any(c.isalpha() for c in key):
		raise ValueError("Key must contain at least one alphabetic character")

	key_letters = [c for c in key if c.isalpha()]
	result = []
	key_index = 0
	key_len = len(key_letters)

	for ch in ciphertext:
		if ch.isalpha():
			k = key_letters[key_index % key_len]
			result.append(_shift_char(ch, k, encrypt=False))
			key_index += 1
		else:
			result.append(ch)

	return ''.join(result)


def get_key():
	while True:
		raw = input("請輸入金鑰 (只允許英文字母) / Enter key (letters only): ").strip()
		if not raw:
			print("[錯誤/Error] 金鑰不能為空 / Key cannot be empty.")
			continue
		if any(c.isalpha() for c in raw):
			return raw
		else:
			print("[錯誤/Error] 金鑰必須包含英文字母 / Key must contain letters.")


def main():
	menu = """
========================================
  維吉尼亞密碼 Vigenère Cipher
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
			plaintext = input("請輸入明文 / Enter plaintext: ")
			key = get_key()
			ciphertext = encrypt(plaintext, key)
			print(f"密文 / Ciphertext: {ciphertext}\n")

		elif choice == '2':
			ciphertext = input("請輸入密文 / Enter ciphertext: ")
			key = get_key()
			plaintext = decrypt(ciphertext, key)
			print(f"明文 / Plaintext: {plaintext}\n")

		elif choice == '3':
			# 暴力破解 / Brute-force
			ciphertext = input("請輸入密文 / Enter ciphertext: ")
			while True:
				raw = input("請輸入最大金鑰長度 (1-10，預設 3) / Enter max key length (1-10, default 3): ").strip()
				if not raw:
					maxlen = 3
					break
				try:
					maxlen = int(raw)
					if 1 <= maxlen <= 10:
						break
					else:
						print("[錯誤/Error] 請輸入 1 到 10 之間的數字 / Enter 1-10.")
				except ValueError:
					print("[錯誤/Error] 請輸入整數 / Please enter an integer.")
			brute_force(ciphertext, maxlen)

		elif choice == '4':
			print("再見 Goodbye!")
			sys.exit(0)
		else:
			print("[錯誤/Error] 請輸入 1 到 10 / Please enter 1-10.")


# 程式進入點
if __name__ == "__main__":
		main()

