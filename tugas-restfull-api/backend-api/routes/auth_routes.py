from flask import Blueprint, request, jsonify
from config.database import get_db_connection
from helpers.jwt_helper import generate_token
import werkzeug.security as ws
import pymysql

auth_bp = Blueprint('auth_bp', __name__)

@auth_bp.route('/api/register', methods=['POST'])
def register():
    data = request.get_json()
    if not data or not data.get('username') or not data.get('email') or not data.get('password'):
        return jsonify({'error': 'Semua data registrasi wajib diisi!'}), 400

    role = 'admin'
    hashed_password = ws.generate_password_hash(data['password'])
    
    conn = get_db_connection()
    try:
        with conn.cursor() as cursor:
            sql = "INSERT INTO users (username, email, password, role) VALUES (%s, %s, %s, %s)"
            cursor.execute(sql, (data['username'], data['email'], hashed_password, role))
        conn.commit()
        return jsonify({'message': 'Akun Admin berhasil didaftarkan ke MySQL!'}), 201
    except pymysql.err.IntegrityError:
        return jsonify({'error': 'Username atau Email sudah digunakan orang lain!'}), 400
    finally:
        conn.close()

@auth_bp.route('/api/login', methods=['POST'])
def login():
    data = request.get_json()
    if not data or not data.get('email') or not data.get('password'):
        return jsonify({'error': 'Email dan password tidak boleh kosong!'}), 400
    
    conn = get_db_connection()
    with conn.cursor() as cursor:
        cursor.execute("SELECT * FROM users WHERE email = %s", (data['email'],))
        user = cursor.fetchone()
    conn.close()

    if user and ws.check_password_hash(user['password'], data['password']):
        token = generate_token(user['id'], user['username'], user['role'])
        return jsonify({
            'message': 'Login Admin berhasil! Akses penuh diberikan.',
            'access_token': token
        }), 200
    
    return jsonify({'error': 'Email atau password Anda salah!'}), 401