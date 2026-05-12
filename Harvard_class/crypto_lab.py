from Crypto.Cipher import AES, DES
from Crypto.Util.Padding import pad, unpad
from Crypto.Util import Counter
def to_hex(b: bytes)-> str:
    return b.hex()
def hex_group(h: str, group=32):
    """Group hex into lines (group chars per line, default 16 bytes = 32 hex chars)."""
    return "\n".join(h[i:i+group] for i in range(0,len(h),group))
def print_kv(k, v):
    print(f"{k}:{v}")
plaintext=b"this is my super secret message to encrypt" 
key_str="mysecretpassword"  
key_aes=key_str.encode("utf-8")  
key_des=key_str[:8].encode("utf-8")  
iv_aes=b"IV_for_AES_mode!"   
iv_des=b"DESisIV!"          
BLOCK_AES=16
BLOCK_DES=8
print_kv("Plaintext (utf-8)",plaintext.decode())
print_kv("Plaintext length (bytes)",len(plaintext))
print_kv("AES key (bytes)",key_aes)
print_kv("DES key (bytes)",key_des)
print_kv("AES IV (bytes)",iv_aes)
print_kv("DES IV (bytes)",iv_des)
print()
def do_alg_modes(name: str,cipher_ctor,key: bytes,block_size: int,iv: bytes):
    out = {}
    # CBC
    mode_cbc=AES.MODE_CBC if name=="AES" else DES.MODE_CBC
    cipher_cbc=cipher_ctor(key, mode_cbc,iv)
    ct_cbc=cipher_cbc.encrypt(pad(plaintext,block_size))
    out["CBC_ct_hex"]=to_hex(ct_cbc)
    out["CBC_len"]=len(ct_cbc)
    pt_cbc=unpad(cipher_ctor(key, mode_cbc, iv).decrypt(ct_cbc), block_size)
    out["CBC_ok"]=(pt_cbc==plaintext)
    # ECB
    mode_ecb=AES.MODE_ECB if name=="AES" else DES.MODE_ECB
    cipher_ecb=cipher_ctor(key, mode_ecb)
    ct_ecb=cipher_ecb.encrypt(pad(plaintext, block_size))
    out["ECB_ct_hex"]=to_hex(ct_ecb)
    out["ECB_len"]=len(ct_ecb)
    pt_ecb=unpad(cipher_ctor(key, mode_ecb).decrypt(ct_ecb), block_size)
    out["ECB_ok"]=(pt_ecb==plaintext)
    return out
aes = do_alg_modes("AES",AES.new,key_aes, BLOCK_AES,iv_aes)
des = do_alg_modes("DES",DES.new,key_des, BLOCK_DES,iv_des)
print("Algorithm | Mode | Key(bytes) | Block | IV | Ciphertext Len | Decrypt OK")
print("--------------------------------------------------------------------------")
print(f"AES-128   | CBC  | 16         | 16    | Yes| {aes['CBC_len']:>4}           | {aes['CBC_ok']}")
print(f"AES-128   | ECB  | 16         | 16    | No | {aes['ECB_len']:>4}           | {aes['ECB_ok']}")
print(f"DES       | CBC  | 8          | 8     | Yes| {des['CBC_len']:>4}           | {des['CBC_ok']}")
print(f"DES       | ECB  | 8          | 8     | No | {des['ECB_len']:>4}           | {des['ECB_ok']}")
print()
print("[AES-CBC] Ciphertext (hex):")
print(hex_group(aes["CBC_ct_hex"]))
print("\n[AES-ECB] Ciphertext (hex):")
print(hex_group(aes["ECB_ct_hex"]))
print("\n[DES-CBC] Ciphertext (hex):")
print(hex_group(des["CBC_ct_hex"]))
print("\n[DES-ECB] Ciphertext (hex):")
print(hex_group(des["ECB_ct_hex"]))
print()
print(" CBC and ECB have the same ciphertext length.\n")
