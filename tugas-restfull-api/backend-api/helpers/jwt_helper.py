import jwt
import datetime
from flask import request, jsonify
from functools import wraps

SECRET_KEY = "MAHASISWA_SMT4_RAHMA"

def generate_token(user_id, username, role='user'):
    try:
        payload = {
            'user_id': user_id,
            'username': username,
            'role': role,  
            'exp': datetime.datetime.utcnow() + datetime.timedelta(hours=2) 
        }
        
        token = jwt.encode(payload, str(SECRET_KEY), algorithm='HS256')
        
        if isinstance(token, bytes):
            return token.decode('utf-8')
            
        return token
    except Exception as e:
        print(f"Error saat generate token: {str(e)}")
        return None

def token_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        token = None
        
        if 'Authorization' in request.headers:
            auth_header = request.headers['Authorization']
            try:
                token = auth_header.split(" ")[1]
            except IndexError:
                return jsonify({'error': 'Format token tidak sesuai (Gunakan Bearer)!'}), 401

        if not token:
            return jsonify({'error': 'Akses ditolak! Anda tidak memiliki token otentikasi.'}), 401

        try:
            decoded_data = jwt.decode(token, str(SECRET_KEY), algorithms=['HS256'])
            
            current_user = {
                'user_id': decoded_data.get('user_id'),
                'username': decoded_data.get('username'),
                'role': decoded_data.get('role', 'user')
            }
        except jwt.ExpiredSignatureError:
            return jsonify({'error': 'Sesi Anda telah berakhir, token kadaluwarsa!'}), 401
        except jwt.InvalidTokenError:
            return jsonify({'error': 'Token tidak valid atau telah dimanipulasi!'}), 401

        return f(current_user, *args, **kwargs)

    return decorated