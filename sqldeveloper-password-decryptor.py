import array
import base64
import hashlib
from Crypto.Cipher import AES
from Crypto.Util.Padding import unpad

db_system_id = ""          # product-preferences.xml ("db.system.id")
encrypted_password = ""  # connections.json ("password")

def decrypt_sqldev_v21(sys_id, enc_pass):
    raw_data = base64.b64decode(enc_pass)
    
    salt = array.array('b', [6, -74, 97, 35, 61, 104, 50, -72]).tobytes()

    key = hashlib.pbkdf2_hmac(
        'sha256',
        sys_id.encode('utf-8'),
        salt,
        5000,
        dklen=32
    )

    iv = raw_data[:16]
    ciphertext = raw_data[16:]

    cipher = AES.new(key, AES.MODE_CBC, iv)
    decrypted = unpad(cipher.decrypt(ciphertext), AES.block_size)
    
    return decrypted.decode('utf-8')

print("Password:", decrypt_sqldev_v21(db_system_id, encrypted_password))
