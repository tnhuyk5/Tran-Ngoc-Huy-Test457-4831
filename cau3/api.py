from flask import Flask, request, jsonify
# Chỉ import ECCCipher từ module cipher.ecc
from cipher.ecc import ECCCipher

app = Flask(__name__)

# Khởi tạo đối tượng ECC CIPHER ALGORITHM
ecc_cipher = ECCCipher()

@app.route('/api/ecc/generate_keys', methods=['GET'])
def ecc_generate_keys():
    try:
        ecc_cipher.generate_keys()
        return jsonify({'message': 'Keys generated successfully'}), 200
    except Exception as e:
        return jsonify({'error': f'Failed to generate keys: {str(e)}'}), 500

@app.route('/api/ecc/sign', methods=['POST'])
def ecc_sign_message():
    data = request.json
    if not data or 'message' not in data:
        return jsonify({'error': 'Missing "message" in request body'}), 400
        
    message = data['message']
    
    try:
        # Giải thích: Hàm load_keys() thường trả về cặp (private_key, public_key)
        private_key, _ = ecc_cipher.load_keys()
        
        # Tiến hành ký số thông điệp
        signature = ecc_cipher.sign(message, private_key)
        signature_hex = signature.hex()
        
        return jsonify({'signature': signature_hex}), 200
    except Exception as e:
        return jsonify({'error': f'Signing failed: {str(e)}'}), 500

@app.route('/api/ecc/verify', methods=['POST'])
def ecc_verify_signature():
    data = request.json
    if not data or 'message' not in data or 'signature' not in data:
        return jsonify({'error': 'Missing "message" or "signature" in request body'}), 400
        
    message = data['message']
    signature_hex = data['signature']
    
    try:
        # Giải thích: Đối với xác thực, ta chỉ cần sử dụng public_key (ở vị trí thứ 2)
        _, public_key = ecc_cipher.load_keys()
        
        # Chuyển đổi chữ ký từ dạng chuỗi Hex về lại dạng Bytes
        signature = bytes.fromhex(signature_hex)
        
        # Gọi hàm xác thực từ class ECCCipher
        is_verified = ecc_cipher.verify(message, signature, public_key)
        
        return jsonify({'is_verified': is_verified}), 200
    except Exception as e:
        return jsonify({'error': f'Verification failed: {str(e)}'}), 500


# Hàm khởi chạy Server Flask
if __name__ == "__main__":
    # Chạy trên localhost cổng 5000 ở chế độ Debug
    app.run(host="0.0.0.0", port=5000, debug=True)