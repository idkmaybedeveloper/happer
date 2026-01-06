"""
   ____________  ______  ________ __
  / ____/ __ \ \/ / __ \/_  __/ // /
 / /   / /_/ /\  / /_/ / / / / // /_
/ /___/ _, _/ / / ____/ / / /__  __/
\____/_/ |_| /_/_/     /_/    /_/   
soo... this script dumps key itself
"""
encrypted_data = getBytes(toAddr(0x001ac93d), 0xc61)
key = bytearray(encrypted_data)
const = 0x39e3c19bbb935373
with open('/tmp/crypt4_key.bin', 'wb') as f:
    f.write(key)

# paste this into ghidra (pls do not forgor to update key and getBytes)
# tl;dr check FUN_0024f090 in lib/arm64-v8a/liberror-code.so
