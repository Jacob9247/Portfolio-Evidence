from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import hashes

# =========================
# 1. Generate key pair
# =========================
private_key = rsa.generate_private_key(
    public_exponent=65537,
    key_size=2048
)

public_key = private_key.public_key()

# Export keys in readable form (for learning/demo purposes)
private_pem = private_key.private_bytes(
    encoding=__import__("cryptography.hazmat.primitives.serialization").hazmat.primitives.serialization.Encoding.PEM,
    format=__import__("cryptography.hazmat.primitives.serialization").hazmat.primitives.serialization.PrivateFormat.PKCS8,
    encryption_algorithm=__import__("cryptography.hazmat.primitives.serialization").hazmat.primitives.serialization.NoEncryption()
)

public_pem = public_key.public_bytes(
    encoding=__import__("cryptography.hazmat.primitives.serialization").hazmat.primitives.serialization.Encoding.PEM,
    format=__import__("cryptography.hazmat.primitives.serialization").hazmat.primitives.serialization.PublicFormat.SubjectPublicKeyInfo
)

print("\n🔐 RSA Secure Communication Simulation")
print("--------------------------------------")

# =========================
# 2. Sender encrypts message
# =========================
message = input("\n📨 Sender: Enter message to encrypt: ").encode()

ciphertext = public_key.encrypt(
    message,
    padding.OAEP(
        mgf=padding.MGF1(algorithm=hashes.SHA256()),
        algorithm=hashes.SHA256(),
        label=None
    )
)

print("\n🔒 Message encrypted and sent!")
print("\n📦 Ciphertext received by receiver:")
print(ciphertext)

# =========================
# 3. Receiver views keys
# =========================
print("\n📥 Receiver: You received encrypted data.")

print("\n🔑 Available keys:")
print("\nPublic Key (can be shared):")
print(public_pem.decode())

print("\nPrivate Key (must be kept secret):")
print(private_pem.decode())

# =========================
# 4. Receiver must choose correct key conceptually
# =========================
choice = input("\nWhich key should be used to decrypt? (public/private): ").strip().lower()

if choice != "private":
    print("\n❌ Incorrect choice.")
    print("Hint: Only the PRIVATE key can decrypt data encrypted with the public key.")
else:
    input("\nPress ENTER to decrypt using PRIVATE key...")

    decrypted = private_key.decrypt(
        ciphertext,
        padding.OAEP(
            mgf=padding.MGF1(algorithm=hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None
        )
    )

    print("\n🔓 Decrypted message:")
    print(decrypted.decode())