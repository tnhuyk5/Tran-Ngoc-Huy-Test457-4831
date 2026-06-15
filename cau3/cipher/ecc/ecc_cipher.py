import ecdsa
import os

# Tạo thư mục chứa khóa nếu chưa tồn tại
if not os.path.exists('cipher/ecc/keys'):
    os.makedirs('cipher/ecc/keys')
    
class ECCCipher:
    def __init__(self):
        pass
    
    def generate_keys(self):
        """Tạo cặp khóa riêng tư và công khai lưu dưới dạng file .pem"""
        # Sử dụng đường cong NIST256p mặc định để đồng bộ mã hóa
        sk = ecdsa.SigningKey.generate(curve=ecdsa.NIST256p)  
        vk = sk.get_verifying_key()       
        
        with open('cipher/ecc/keys/privateKey.pem', 'wb') as p:
            p.write(sk.to_pem())
            
        with open('cipher/ecc/keys/publicKey.pem', 'wb') as p:
            p.write(vk.to_pem())
            
    def load_keys(self):
        """Đọc cặp khóa từ file hệ thống"""
        with open('cipher/ecc/keys/privateKey.pem', 'rb') as p:
            sk = ecdsa.SigningKey.from_pem(p.read())
            
        with open('cipher/ecc/keys/publicKey.pem', 'rb') as p:
            vk = ecdsa.VerifyingKey.from_pem(p.read())
            
        return sk, vk

    def sign(self, message, private_key):
        """Ký dữ liệu số - Đã sửa lỗi encode sang utf-8 hỗ trợ tiếng Việt"""
        if isinstance(message, str):
            message = message.encode('utf-8')
        return private_key.sign(message)
        
    def verify(self, message, signature, public_key):
        """Xác thực chữ ký số sử dụng trực tiếp public_key truyền vào"""
        if isinstance(message, str):
            message = message.encode('utf-8')
        try:
            # Sử dụng tham số public_key được truyền từ API sang để xác thực
            return public_key.verify(signature, message)
        except ecdsa.BadSignatureError:
            return False