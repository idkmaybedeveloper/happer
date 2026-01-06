"""
   _____ _______     _______ _______ __ 
  / ____|  __ \ \   / /  __ \__   __/_ |
 | |    | |__) \ \_/ /| |__) | | |   | |
 | |    |  _  / \   / |  ___/  | |   | |
 | |____| | \ \  | |  | |      | |   | |
  \_____|_|  \_\ |_|  |_|      |_|   |_|
                                        
                                        
"""

encrypted_data = getBytes(toAddr(0x001aad2a), 0x355)
key = bytearray(encrypted_data)
const = 0xd993efbb19cfe32d
with open('/tmp/crypt_key.bin', 'wb') as f:
    f.write(key)

# paste this into ghidra (pls do not forgor to update key and getBytes)
# tl;dr check FUN_0024f090 in lib/arm64-v8a/liberror-code.so
