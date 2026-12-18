import array
import base64
import hashlib
import json
import os
import xml.etree.ElementTree as ET
from Crypto.Cipher import AES
from Crypto.Util.Padding import unpad

SALT = array.array('b', [6, -74, 97, 35, 61, 104, 50, -72]).tobytes()
GCM_NONCE_LEN = 12
GCM_TAG_LEN = 16
GCM_AAD = b"password"

db_system_id = ""          # UUID value or path to product-preferences.xml
encrypted_password = ""  # Base64 password or path to connections.json


def _derive_key(sys_id):
    return hashlib.pbkdf2_hmac(
        'sha256',
        sys_id.encode('utf-8'),
        SALT,
        5000,
        dklen=32
    )


def decrypt_sqldev_v21(sys_id, enc_pass):
    """Decrypts passwords for Oracle SQL Developer 19.2 - 22.2 (AES-256-CBC)."""
    raw_data = base64.b64decode(enc_pass)
    if len(raw_data) <= 16:
        raise ValueError("Encrypted payload too short for AES-CBC.")

    key = _derive_key(sys_id)
    iv = raw_data[:16]
    ciphertext = raw_data[16:]

    cipher = AES.new(key, AES.MODE_CBC, iv)
    decrypted = unpad(cipher.decrypt(ciphertext), AES.block_size)
    return decrypted.decode('utf-8')


def decrypt_sqldev_v24(sys_id, enc_pass):
    """Decrypts passwords for Oracle SQL Developer 23.1 - 24.x (AES-256-GCM)."""
    raw_data = base64.b64decode(enc_pass)
    if len(raw_data) < GCM_NONCE_LEN + GCM_TAG_LEN:
        raise ValueError("Encrypted payload too short for AES-GCM.")

    key = _derive_key(sys_id)
    nonce = raw_data[:GCM_NONCE_LEN]
    ciphertext = raw_data[GCM_NONCE_LEN:-GCM_TAG_LEN]
    tag = raw_data[-GCM_TAG_LEN:]

    cipher = AES.new(key, AES.MODE_GCM, nonce=nonce)
    cipher.update(GCM_AAD)
    decrypted = cipher.decrypt_and_verify(ciphertext, tag)
    return decrypted.decode('utf-8')


def decrypt_sqldev(sys_id, enc_pass):
    """Auto-detects format: tries v23.1/v24 (AES-GCM) first, then falls back to v19.2-v22.2 (AES-CBC)."""
    try:
        return decrypt_sqldev_v24(sys_id, enc_pass)
    except (ValueError, KeyError):
        return decrypt_sqldev_v21(sys_id, enc_pass)


def resolve_db_system_id(value):
    expanded = os.path.expandvars(os.path.expanduser(value))
    if os.path.isfile(expanded):
        tree = ET.parse(expanded)
        for elem in tree.iter():
            if elem.attrib.get('n') == 'db.system.id' and 'v' in elem.attrib:
                return elem.attrib['v']
        raise ValueError(f"'db.system.id' not found in {expanded}")
    return value


def decrypt_connections_file(sys_id, json_path):
    with open(json_path, 'r', encoding='utf-8') as f:
        data = json.load(f)

    results = []
    for conn in data.get('connections', []):
        info = conn.get('info', {})
        enc_pass = info.get('password')
        if not enc_pass:
            continue
        name = conn.get('name', '<unnamed>')
        user = info.get('user', '')
        try:
            password = decrypt_sqldev(sys_id, enc_pass)
            results.append((name, user, password, None))
        except Exception as exc:
            results.append((name, user, None, str(exc)))
    return results


if __name__ == "__main__":
    sys_id = resolve_db_system_id(db_system_id)
    expanded_pass_input = os.path.expandvars(os.path.expanduser(encrypted_password))

    if os.path.isfile(expanded_pass_input):
        entries = decrypt_connections_file(sys_id, expanded_pass_input)
        if not entries:
            print("No saved passwords found in connections.json.")
        for name, user, password, error in entries:
            if error:
                print(f"[{name}] ({user}) -> ERROR: {error}")
            else:
                print(f"[{name}] ({user}) -> {password}")
    else:
        print("Password:", decrypt_sqldev(sys_id, encrypted_password))

