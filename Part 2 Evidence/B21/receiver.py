from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import hashes, serialization

print("\n🔐 SECURE MESSAGE RECEIVER (Decryption + Verification)")
print("------------------------------------------------------")

# =========================
# 1. Receiver keypair
# =========================
private_key = rsa.generate_private_key(
    public_exponent=65537,
    key_size=2048
)

public_key = private_key.public_key()

public_pem = public_key.public_bytes(
    encoding=serialization.Encoding.PEM,
    format=serialization.PublicFormat.SubjectPublicKeyInfo
)

# =========================
# 2. Share public key
# =========================
print("\n📤 SHARE THIS PUBLIC KEY WITH SENDER:\n")
print(public_pem.decode())

input("\n⏳ Press ENTER when sender has responded...")

# =========================
# 3. Receive data
# =========================
ciphertext = bytes.fromhex(input("\n📥 Paste CIPHERTEXT:\n"))

signature = bytes.fromhex(input("\n📥 Paste SIGNATURE:\n"))

print("\n📥 Paste SENDER PUBLIC KEY")
print("Type END on a new line when finished:\n")

lines = []
while True:
    line = input()
    if line.strip() == "END":
        break
    lines.append(line)

sender_public_pem = "\n".join(lines).encode()

sender_public_key = serialization.load_pem_public_key(sender_public_pem)

# =========================
# 4. Decrypt message
# =========================
print("\n🔓 Decrypting...")

try:
    decrypted = private_key.decrypt(
        ciphertext,
        padding.OAEP(
            mgf=padding.MGF1(algorithm=hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None
        )
    )

    print("\n📨 DECRYPTED MESSAGE:")
    print(decrypted.decode())

except Exception as e:
    print("\n❌ Decryption failed!")
    print(e)
    exit()

# =========================
# 5. Verify signature
# =========================
print("\n🔍 Verifying signature...")

try:
    sender_public_key.verify(
        signature,
        decrypted,
        padding.PSS(
            mgf=padding.MGF1(hashes.SHA256()),
            salt_length=padding.PSS.MAX_LENGTH
        ),
        hashes.SHA256()
    )

    print("\n✅ SIGNATURE VERIFIED")
    print("✔ Message is authentic and unchanged")

except Exception as e:
    print("\n❌ SIGNATURE VERIFICATION FAILED")
    print("⚠ Message may be tampered with or sender is fake")
    print(e)