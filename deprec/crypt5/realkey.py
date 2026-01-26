"""
   ____________  ______  ________ __
  / ____/ __ \ \/ / __ \/_  __/ // /
 / /   / /_/ /\  / /_/ / / / / // /_
/ /___/ _, _/ / / ____/ / / /__  __/
\____/_/ |_| /_/_/     /_/    /_/   
"""
import base64
import sys
import os
import re

def to_pem(idx):
    in_path = f'/tmp/crypt5_key_{idx}_decrypted.bin'
    if not os.path.exists(in_path):
        return

    with open(in_path, 'rb') as f:
        raw_data = f.read()

    key_id = "unknown"
    if b'|' in raw_data:
        parts = raw_data.split(b'|', 1)
        key_id = parts[0].decode(errors='ignore')
        data = parts[1]
    else:
        data = raw_data

    # 2. search real base64 start (RSA keys always start with MII)
    mii_start = data.find(b'MII')
    if mii_start != -1:
        data = data[mii_start:]
    
    # 3. clean from everything that is not base64 (letters, numbers, +, /)
    # this will remove extra '|', null bytes and garbage at the end
    data = re.sub(b'[^a-zA-Z0-9+/]', b'', data)
    
    # 4. cut to multiple of 4 (base64 blocks of 4 characters)
    # extra 1-3 characters at the end are always garbage from XOR or strlen cut
    valid_len = (len(data) // 4) * 4
    data = data[:valid_len]
    
    if not data:
        print(f"Key {idx}: No valid Base64 data found")
        return

    try:
        key_content = base64.b64decode(data)
        
        # gen PEM
        pem = b"-----BEGIN RSA PRIVATE KEY-----\n"
        b64_text = base64.b64encode(key_content).decode('ascii')
        for i in range(0, len(b64_text), 64):
            pem += b64_text[i:i+64].encode('ascii') + b"\n"
        pem += b"-----END RSA PRIVATE KEY-----\n"

        out_path = f'./key_{idx}_{key_id}.pem'
        with open(out_path, 'wb') as f:
            f.write(pem)
        print(f"Key {idx} (ID: {key_id}) saved successfully to {out_path}")
        
    except Exception as e:
        print(f"Error processing key {idx}: {e}")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        to_pem(int(sys.argv[1]))
    else:
        print("Processing all keys with robust mode...")
        for i in range(10):
            to_pem(i)