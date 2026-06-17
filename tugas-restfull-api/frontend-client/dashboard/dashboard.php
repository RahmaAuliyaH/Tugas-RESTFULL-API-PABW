<!DOCTYPE html>
<html lang="id">
<head>
    <meta charset="UTF-8">
    <title>Dashboard Akademik</title>
    <link rel="stylesheet" href="dashboard.css?v=1">
</head>
<body>
    <div class="header">
        <h2>Sistem Manajemen Data Mahasiswa</h2>
        <button class="btn-logout" onclick="logout()">Keluar Aplikasi</button>
    </div>

    <button id="btnAddData" class="btn-add" onclick="openAddModal()">+ Tambah Mahasiswa</button>

    <table>
        <thead>
            <tr>
                <th style="width: 60px;">ID</th>
                <th>Nama Lengkap</th>
                <th>NIM</th>
                <th>Program Studi</th>
                <th style="width: 150px;">Aksi</th>
            </tr>
        </thead>
        <tbody id="mahasiswaTableBody"></tbody>
    </table>

    <div id="crudModal" class="modal">
        <div class="modal-content">
            <h3 id="modalTitle">Tambah Mahasiswa</h3>
            <form id="mhsForm">
                <input type="hidden" id="mhsId">
                <div class="form-group">
                    <label>Nama Lengkap</label>
                    <input type="text" id="nama" required>
                </div>
                <div class="form-group">
                    <label>NIM</label>
                    <input type="text" id="nim" required>
                </div>
                <div class="form-group">
                    <label>Program Studi</label>
                    <input type="text" id="jurusan" required>
                </div>
                <div class="modal-actions">
                    <button type="button" class="btn-cancel" onclick="closeModal()">Batal</button>
                    <button type="submit" class="btn-save">Simpan Data</button>
                </div>
            </form>
        </div>
    </div>

    <script src="dashboard.js"></script>
</body>
</html>