"""
   _____ _______     _______ _______ ____  
  / ____|  __ \ \   / /  __ \__   __|___ \ 
 | |    | |__) \ \_/ /| |__) | | |    __) |
 | |    |  _  / \   / |  ___/  | |   |__ < 
 | |____| | \ \  | |  | |      | |   ___) |
  \_____|_|  \_\ |_|  |_|      |_|  |____/ 
                                           
"""
import struct
with open('/tmp/crypt3_key.bin', 'rb') as f:
    encrypted = bytearray(f.read())

# contant for XOR dec (from native)
const = 0xffc3978bc98f5399
const_bytes = struct.pack('<Q', const)  # 8 byte constance

# decode ( FUN_0024f090 for local_b0[2])
decrypted = bytearray(len(encrypted))
lVar88 = 0

# XOR decode (as in native)
while lVar88 < 0xc50:
    # XOR with constant
    for i in range(16):
        if lVar88 + i < len(encrypted):
            decrypted[lVar88 + i] = encrypted[lVar88 + i] ^ const_bytes[i % 8]
    lVar88 += 16

for i in range(lVar88, len(encrypted)):
    decrypted[i] = encrypted[i] ^ const_bytes[i % 8]

# fin XOR bytes (multiple bytes + ulong)
if len(decrypted) > 0xc58:
    decrypted[0xc58] ^= 0x99
if len(decrypted) > 0xc59:
    decrypted[0xc59] ^= 0x53
if len(decrypted) > 0xc5a:
    decrypted[0xc5a] ^= 0x8f
if len(decrypted) > 0xc5b:
    decrypted[0xc5b] ^= 0xc9
if len(decrypted) > 0xc5c:
    decrypted[0xc5c] ^= 0x8b
if len(decrypted) > 0xc50:
    ulong_val = struct.unpack('<Q', decrypted[0xc50:0xc58])[0]
    ulong_val ^= 0xffc3978bc98f5399
    struct.pack_into('<Q', decrypted, 0xc50, ulong_val)

with open('/tmp/crypt3_key_decrypted.bin', 'wb') as f:
    f.write(decrypted)

print(f"decoded {len(decrypted)} byte")
print(f"first 100 byte (hex):")
print(decrypted[:100].hex())
if decrypted[:3] == b'---' or decrypted[0:3] == b'MII':
    print("\nlooks like PEM or base64 key!")
    try:
        text = decrypted.decode('utf-8', errors='ignore')
        if 'BEGIN' in text or 'PRIVATE' in text or 'KEY' in text:
            print("\n[ok] found PEM key! :p")
            print(text[:500])
    except:
        pass
