import hashlib
import time

def calculate_hash(nickname, nonce):
    # 计算 SHA-256 哈希
    value = f"{nickname}{nonce}".encode()
    return hashlib.sha256(value).hexdigest()

def proof_of_work(nickname, zeros):
    nonce = 0
    start_time = time.time()  # 记录开始时间

    while True:
        hash_value = calculate_hash(nickname, nonce)
        if hash_value.startswith(zeros):
            elapsed_time = time.time() - start_time  # 计算花费的时间
            print(f"满足 {len(zeros)} 个 0 开头的哈希值:")
            print(f"Nonce: {nonce}")
            print(f"Hash 内容: {nickname}{nonce}")
            print(f"Hash 值: {hash_value}")
            print(f"花费的时间: {elapsed_time:.4f} 秒")
            break
        nonce += 1

# 用户昵称
nickname = "thinktennis"

# 进行 POW 运算，首先满足 4 个 0 开头的哈希值
proof_of_work(nickname, "0000")

# 进行 POW 运算，满足 5 个 0 开头的哈希值
proof_of_work(nickname, "00000")

# chaodawang切换到thinktennis，再次提交