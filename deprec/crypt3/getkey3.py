"""
   _____ _______     _______ _______ ____  
  / ____|  __ \ \   / /  __ \__   __|___ \ 
 | |    | |__) \ \_/ /| |__) | | |    __) |
 | |    |  _  / \   / |  ___/  | |   |__ < 
 | |____| | \ \  | |  | |      | |   ___) |
  \_____|_|  \_\ |_|  |_|      |_|  |____/ 
                                           
                                           
"""
encrypted_data = getBytes(toAddr(0x001abce0), 0xc5d)
key = bytearray(encrypted_data)
const = 0xffc3978bc98f5399
with open('/tmp/crypt3_key.bin', 'wb') as f:
    f.write(key)

# paste this into ghidra (pls do not forgor to update key and getBytes)
# tl;dr check FUN_0024f090 in lib/arm64-v8a/liberror-code.so
