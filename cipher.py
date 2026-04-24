def cipher_encrypt(plaintext: str, key: int) -> str:
    """ Encrypts the plaintext using a simple substitution cipher based on the provided key."""
    encrypted = ""
    for ch in plaintext:
        encrypted += chr((ord(ch) + key) % 26 + ord('A')) if ch.isalpha() else ch
    return encrypted

def cipher_decrypt(ciphertext: str, key: int) -> str:
    """ Decrypts the ciphertext using the same key used for encryption."""
    decrypted = ""
    for ch in ciphertext:
        decrypted += chr((ord(ch) - key) % 26 + ord('A')) if ch.isalpha() else ch
    return decrypted