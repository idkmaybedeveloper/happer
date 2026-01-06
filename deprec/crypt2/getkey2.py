"""
   _____ _______     _______ _______ ___  
  / ____|  __ \ \   / /  __ \__   __|__ \ 
 | |    | |__) \ \_/ /| |__) | | |     ) |
 | |    |  _  / \   / |  ___/  | |    / / 
 | |____| | \ \  | |  | |      | |   / /_ 
  \_____|_|  \_\ |_|  |_|      |_|  |____|
                                          

"""
encrypted_data = getBytes(toAddr(0x001ab07f), 0xc61)
key = bytearray(encrypted_data)
const = 0xeb279b691ff3fb37
with open('/tmp/crypt2_key.bin', 'wb') as f:
    f.write(key)

# paste this into ghidra (pls do not forgor to update key and getBytes)
# tl;dr check FUN_0024f090 in lib/arm64-v8a/liberror-code.so
