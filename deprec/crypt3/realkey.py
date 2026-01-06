"""
   _____ _______     _______ _______ ____  
  / ____|  __ \ \   / /  __ \__   __|___ \ 
 | |    | |__) \ \_/ /| |__) | | |    __) |
 | |    |  _  / \   / |  ___/  | |   |__ < 
 | |____| | \ \  | |  | |      | |   ___) |
  \_____|_|  \_\ |_|  |_|      |_|  |____/ 
                                           
"""
import base64
with open('/tmp/crypt3_key_decrypted.bin', 'rb') as f:
    data = f.read()

try:
    key_data = base64.b64decode(data)

    pem_key = b"-----BEGIN RSA PRIVATE KEY-----\n"
    b64_text = base64.b64encode(key_data).decode('ascii')
    for i in range(0, len(b64_text), 64):
        pem_key += b64_text[i:i+64].encode('ascii') + b"\n"

    pem_key += b"-----END RSA PRIVATE KEY-----\n"

    with open('/tmp/crypt3_key.pem', 'wb') as f:
        f.write(pem_key)

    print("key saved in /tmp/crypt3_key.pem")
    print(f"key lenght: {len(key_data)} byte")
    print(key_data[:200].hex())

except Exception as e:
    print(f"error dec base64: {e}")
    try:
        text = data.decode('utf-8', errors='ignore')
        text = ''.join(text.split())
        key_data = base64.b64decode(text)

        pem_key = b"-----BEGIN RSA PRIVATE KEY-----\n"
        b64_text = base64.b64encode(key_data).decode('ascii')
        for i in range(0, len(b64_text), 64):
            pem_key += b64_text[i:i+64].encode('ascii') + b"\n"
        pem_key += b"-----END RSA PRIVATE KEY-----\n"

        with open('/tmp/crypt3_key.pem', 'wb') as f:
            f.write(pem_key)

        print("key saved")
    except Exception as e2:
        print(f"fuck... err: {e2}")
