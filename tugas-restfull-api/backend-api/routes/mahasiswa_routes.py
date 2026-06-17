from flask import Blueprint, request, jsonify
from config.database import get_db_connection
from helpers.jwt_helper import token_required
import pymysql

mahasiswa_bp = Blueprint('mahasiswa_bp', __name__)

@mahasiswa_bp.route('/api/mahasiswa', methods=['GET', 'POST'])
@token_required
def handle_mahasiswa(current_user):
    conn = get_db_connection()
    
    if request.method == 'GET':
        with conn.cursor() as cursor:
            cursor.execute("SELECT * FROM mahasiswa ORDER BY id DESC")
            data = cursor.fetchall()
        conn.close()
        return jsonify(data), 200

    elif request.method == 'POST':
        data = request.get_json()
        if not data or not data.get('nama') or not data.get('nim') or not data.get('jurusan'):
            return jsonify({'error': 'Data mahasiswa baru kurang lengkap!'}), 400
        try:
            with conn.cursor() as cursor:
                sql = "INSERT INTO mahasiswa (nama, nim, jurusan) VALUES (%s, %s, %s)"
                cursor.execute(sql, (data['nama'], data['nim'], data['jurusan']))
            conn.commit()
            return jsonify({'message': 'Data mahasiswa berhasil ditambahkan!'}), 201
        except pymysql.err.IntegrityError:
            return jsonify({'error': 'NIM tersebut sudah terdaftar!'}), 400
        finally:
            conn.close()

@mahasiswa_bp.route('/api/mahasiswa/<int:id>', methods=['GET', 'PUT', 'DELETE'])
@token_required
def handle_single_mahasiswa(current_user, id):
    conn = get_db_connection()
    
    if request.method == 'GET':
        with conn.cursor() as cursor:
            cursor.execute("SELECT * FROM mahasiswa WHERE id = %s", (id,))
            mhs = cursor.fetchone()
        conn.close()
        if mhs: return jsonify(mhs), 200
        return jsonify({'error': 'Data tidak ditemukan!'}), 404

    elif request.method == 'PUT':
        data = request.get_json()
        with conn.cursor() as cursor:
            sql = "UPDATE mahasiswa SET nama=%s, nim=%s, jurusan=%s WHERE id=%s"
            cursor.execute(sql, (data['nama'], data['nim'], data['jurusan'], id))
        conn.commit()
        conn.close()
        return jsonify({'message': 'Data mahasiswa berhasil diubah!'}), 200

    elif request.method == 'DELETE':
        with conn.cursor() as cursor:
            sql = "DELETE FROM mahasiswa WHERE id = %s"
            cursor.execute(sql, (id,))
        conn.commit()
        conn.close()
        return jsonify({'message': 'Data mahasiswa berhasil dihapus!'}), 200