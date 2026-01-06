"""
   ____________  ______  ________ __
  / ____/ __ \ \/ / __ \/_  __/ // /
 / /   / /_/ /\  / /_/ / / / / // /_
/ /___/ _, _/ / / ____/ / / /__  __/
\____/_/ |_| /_/_/     /_/    /_/   
soo... this script decrypts key dump from getkey.py
"""
import struct
with open('/tmp/crypt4_key.bin', 'rb') as f:
    encrypted = bytearray(f.read())

# contant for XOR dec (from native)
const = 0x39e3c19bbb935373
const_bytes = struct.pack('<Q', const)  # 8 byte constance

# decode ( FUN_0024f090 for local_b0[3])
decrypted = bytearray(len(encrypted))
lVar88 = 0

# XOR decode (as in native)
while lVar88 < len(encrypted) - 16:
    # XOR with constant
    for i in range(16):
        if lVar88 + i < len(encrypted):
            decrypted[lVar88 + i] = encrypted[lVar88 + i] ^ const_bytes[i % 8]
    lVar88 += 16

for i in range(lVar88, len(encrypted)):
    decrypted[i] = encrypted[i] ^ const_bytes[i % 8]

# fin XOR byte (last byte, XOR with 0x73)
if len(decrypted) > 0:
    decrypted[-1] ^= 0x73

with open('/tmp/crypt4_key_decrypted.bin', 'wb') as f:
    f.write(decrypted)

print(f"decoded {len(decrypted)} byte")
print(f"first 100 byte (hex):")
print(decrypted[:100].hex())

# Проверяем, похож ли результат на RSA ключ
if decrypted[:3] == b'---' or decrypted[0:3] == b'MII':
    print("\nlooks like PEM or base64 key!")
    try:
        text = decrypted.decode('utf-8', errors='ignore')
        if 'BEGIN' in text or 'PRIVATE' in text or 'KEY' in text:
            print("\n[ok] found PEM key! :p")
            print(text[:500])
    except:
        pass
