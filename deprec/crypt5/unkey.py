"""
   ____________  ______  ________ __
  / ____/ __ \ \/ / __ \/_  __/ // /
 / /   / /_/ /\  / /_/ / / / / // /_
/ /___/ _, _/ / / ____/ / / /__  __/
\____/_/ |_| /_/_/     /_/    /_/   
Updated for Crypt5 (v5) - Decrypts key dumps with proper string truncation
"""
import struct
import os

KEYS_CONFIG = {
    0: {"const": 0x89f52b3945a9b135, "tail": lambda b: xor_at(b, 0xc60, [0x35, 0xb1])},
    1: {"const": 0xe7bf0d27d93d3145, "tail": lambda b: xor_tail(b, 0xc60, 0xd93d3145, [0x27, 0x0d], 4)},
    2: {"const": 0xbb2103bf0b4d771d, "tail": lambda b: xor_tail(b, 0xc60, 0xbb2103bf0b4d771d, [0x1d, 0x77], 8)},
    3: {"const": 0xd993efbb19cfe32d, "tail": lambda b: xor_at(b, 0xc60, [0x2d, 0xe3])},
    4: {"const": 0x5f694973d3c78945, "tail": lambda b: xor_tail(b, 0xc60, 0xd3c78945, [0x73, 0x49], 4)},
    5: {"const": 0xeb279b691ff3fb37, "tail": lambda b: xor_tail(b, 0xc60, 0x1ff3fb37, [0x69, 0x9b], 4)},
    6: {"const": 0xf553e56763671535, "tail": lambda b: xor_tail(b, 0xc60, 0x63671535, [0x67, 0xe5], 4)},
    7: {"const": 0xffc3978bc98f5399, "tail": lambda b: xor_tail(b, 0xc60, 0xc98f5399, [0x8b, 0x97], 4)},
    8: {"const": 0x9bd595af851d8be7, "tail": lambda b: xor_tail(b, 0xc60, 0x9bd595af851d8be7, [0xe7, 0x8b], 8)},
    9: {"const": 0x39e3c19bbb935373, "tail": lambda b: xor_at(b, 0xc60, [0x73, 0x53])},
}

def xor_at(buf, pos, bytes_list):
    for i, b in enumerate(bytes_list):
        if pos + i < len(buf):
            buf[pos + i] ^= b
    return buf

def xor_tail(buf, pos, val, extra_bytes, val_size):
    if val_size == 4:
        packed = struct.pack('<I', val & 0xFFFFFFFF)
    else:
        packed = struct.pack('<Q', val)
    for i in range(val_size):
        if pos + i < len(buf):
            buf[pos + i] ^= packed[i]
    return xor_at(buf, pos + val_size, extra_bytes)

def decrypt_key(idx):
    in_path = f'/tmp/crypt5_key_{idx}.bin'
    if not os.path.exists(in_path):
        return
    
    with open(in_path, 'rb') as f:
        encrypted = bytearray(f.read())
    
    config = KEYS_CONFIG[idx]
    const_bytes = struct.pack('<Q', config["const"])
    
    decrypted = bytearray(len(encrypted))
    for i in range(len(encrypted)):
        decrypted[i] = encrypted[i] ^ const_bytes[i % 8]
    
    decrypted = config["tail"](decrypted)
    
    # КРИТИЧНО: Обрезаем по первому NULL байту (как strlen в нативном коде)
    null_pos = decrypted.find(0)
    if null_pos != -1:
        decrypted = decrypted[:null_pos]
        
    out_path = f'/tmp/crypt5_key_{idx}_decrypted.bin'
    with open(out_path, 'wb') as f:
        f.write(decrypted)
    
    print(f"Key {idx}: Decrypted -> {out_path} ({len(decrypted)} bytes)")
    if b'MII' in decrypted or b'PRIVATE' in decrypted:
        print(f"  [!] Looks like a valid RSA key!")

if __name__ == "__main__":
    for i in range(10):
        decrypt_key(i)
