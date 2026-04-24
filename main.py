import typer
from cipher import cipher_encrypt, cipher_decrypt

app = typer.Typer()

@app.command()
def encrypt(plaintext: str, key: int):
    """ Encrypts the plaintext using a simple substitution cipher based on the provided key."""
    print(cipher_encrypt(plaintext, key))

@app.command()
def decrypt(ciphertext: str, key: int):
    """ Decrypts the ciphertext using the same key used for encryption."""
    print(cipher_decrypt(ciphertext, key))

if __name__ == "__main__":
    app()