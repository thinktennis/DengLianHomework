import os
import hashlib
import base64
from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import hashes


def generate_key_pair():
    # 生成 RSA 公私钥对
    private_key = rsa.generate_private_key(
        public_exponent=65537,
        key_size=2048,
        backend=default_backend()
    )
    public_key = private_key.public_key()
    return private_key, public_key


def pow_nickname(nickname):
    # 符合 POW 的 nonce 查找
    nonce = 0
    while True:
        data = f"{nickname}{nonce}".encode()
        hash_result = hashlib.sha256(data).hexdigest()
        if hash_result.startswith("0000"):
            return nonce, hash_result
        nonce += 1


def sign_message(private_key, message):
    # 用私钥对消息进行签名
    signature = private_key.sign(
        message,
        padding.PSS(
            mgf=padding.MGF1(hashes.SHA256()),
            salt_length=padding.PSS.MAX_LENGTH
        ),
        hashes.SHA256()
    )
    return signature


def verify_signature(public_key, message, signature):
    # 用公钥验证签名
    try:
        public_key.verify(
            signature,
            message,
            padding.PSS(
                mgf=padding.MGF1(hashes.SHA256()),
                salt_length=padding.PSS.MAX_LENGTH
            ),
            hashes.SHA256()
        )
        return True
    except:
        return False


def main():
    # 生成公私钥对
    private_key, public_key = generate_key_pair()

    # 设置昵称
    nickname = "Alice"
    nonce, hash_value = pow_nickname(nickname)

    print(f"Nonce: {nonce}")
    print(f"Hash: {hash_value}")

    message = f"{nickname}{nonce}".encode()

    # 用私钥签名
    signature = sign_message(private_key, message)
    print(f"Signature: {base64.b64encode(signature).decode()}")

    # 验证签名
    is_valid = verify_signature(public_key, message, signature)
    print(f"Is the signature valid? {is_valid}")


if __name__ == "__main__":
    main()
