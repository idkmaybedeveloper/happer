"""
   ____________  ______  ________ __
  / ____/ __ \ \/ / __ \/_  __/ // /
 / /   / /_/ /\  / /_/ / / / / // /_
/ /___/ _, _/ / / ____/ / / /__  __/
\____/_/ |_| /_/_/     /_/    /_/   
Updated for Crypt5 (v5) dumps all 10 fucking keys
"""
# FUN_002599d4
keys_info = [
    (0x1adc27, 0xc62), (0x1ae889, 0xc66), (0x1af4ef, 0xc6a),
    (0x1b0159, 0xc62), (0x1b0dbb, 0xc66), (0x1b1a21, 0xc66),
    (0x1b2687, 0xc66), (0x1b32ed, 0xc66), (0x1b3f53, 0xc6a),
    (0x1b4bbd, 0xc62)
]

for i, info in enumerate(keys_info):
    addr = info[0]
    size = info[1]
    data = getBytes(toAddr(addr), size)
    filename = '/tmp/crypt5_key_{}.bin'.format(i)
    
    with open(filename, 'wb') as f:
        f.write(data)
    
    print("Dumped key {} from {}".format(i, hex(addr)))