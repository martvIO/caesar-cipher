def encrypt(plaintext: str, key: int) -> str:
    """ Encrypts the plaintext using a simple substitution cipher based on the provided key."""
    encrypted = ""
    for ch in plaintext:
        encrypted += chr((ord(ch) + key) % 26 + ord('a')) 
    return encrypted