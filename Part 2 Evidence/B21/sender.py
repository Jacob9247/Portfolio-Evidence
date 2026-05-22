from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import hashes, serialization

print("\n🔐 SECURE MESSAGE SENDER (Encryption + Signature)")
print("--------------------------------------------------")

# =========================
# 1. Sender keypair (for signing)
# =========================
sender_private_key = rsa.generate_private_key(
    public_exponent=65537,
    key_size=2048
)

sender_public_key = sender_private_key.public_key()

sender_public_pem = sender_public_key.public_bytes(
    encoding=serialization.Encoding.PEM,
    format=serialization.PublicFormat.SubjectPublicKeyInfo
)

# =========================
# 2. Get receiver public key (SAFE MULTI-LINE INPUT)
# =========================
print("\n📥 Paste RECEIVER PUBLIC KEY")
print("Type END on a new line when finished:\n")

lines = []
while True:
    line = input()
    if line.strip() == "END":
        break
    lines.append(line)

receiver_public_pem = "\n".join(lines).encode()

receiver_public_key = serialization.load_pem_public_key(receiver_public_pem)

# =========================
# 3. Message input
# =========================
message = input("\n📨 Enter message to encrypt: ").encode()

# =========================
# 4. Encrypt message
# =========================
ciphertext = receiver_public_key.encrypt(
    message,
    padding.OAEP(
        mgf=padding.MGF1(algorithm=hashes.SHA256()),
        algorithm=hashes.SHA256(),
        label=None
    )
)

# =========================
# 5. Sign message
# =========================
signature = sender_private_key.sign(
    message,
    padding.PSS(
        mgf=padding.MGF1(hashes.SHA256()),
        salt_length=padding.PSS.MAX_LENGTH
    ),
    hashes.SHA256()
)

# =========================
# 6. Output results
# =========================
print("\n🔒 MESSAGE SENT SUCCESSFULLY!")

print("\n📤 CIPHERTEXT:")
print(ciphertext.hex())

print("\n📤 SIGNATURE:")
print(signature.hex())

print("\n📤 SENDER PUBLIC KEY (for verification):")
print(sender_public_pem.decode())

print("\n✅ Done:")
print("- Encrypted with RECEIVER public key")
print("- Signed with SENDER private key")