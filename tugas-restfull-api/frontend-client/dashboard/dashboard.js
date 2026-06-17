const API_URL = "http://127.0.0.1:5000/api";

function parseJwt(token) {
    try {
        return JSON.parse(atob(token.split('.')[1]));
    } catch (e) {
        return null;
    }
}

function checkToken() {
    const token = localStorage.getItem('jwt_token');
    if (!token) {
        window.location.href = '../login/login.php';
        return;
    }

    const userData = parseJwt(token);
    if(userData) {
        // Tampilkan nama dan keterangan ADMIN di badge atas
        document.getElementById('userBadge').innerText = `${userData.username.toUpperCase()} (${userData.role.toUpperCase()})`;
    }
}

async function loadMahasiswa() {
    const token = localStorage.getItem('jwt_token');
    
    try {
        const res = await fetch(`${API_URL}/mahasiswa`, {
            method: 'GET',
            headers: { 'Authorization': `Bearer ${token}` }
        });

        if (res.status === 401 || res.status === 403) {
            logout();
            return;
        }

        const data = await res.json();
        const tbody = document.getElementById('mahasiswaTableBody');
        tbody.innerHTML = '';

        if(data.length === 0) {
            tbody.innerHTML = `<tr><td colspan="5" style="text-align:center; color:#64748b;">Tidak ada data mahasiswa.</td></tr>`;
            return;
        }

        data.forEach(mhs => {
            // Semua baris mendapatkan tombol aktif tanpa pengecekan status disabled lagi
            tbody.innerHTML += `
                <tr>
                    <td>${mhs.id}</td>
                    <td>${mhs.nama}</td>
                    <td>${mhs.nim}</td>
                    <td>${mhs.jurusan}</td>
                    <td>
                        <button class="btn-edit" onclick="openEditModal(${mhs.id}, '${mhs.nama}', '${mhs.nim}', '${mhs.jurusan}')">Edit</button>
                        <button class="btn-delete" onclick="deleteMahasiswa(${mhs.id})">Hapus</button>
                    </td>
                </tr>
            `;
        });
    } catch (err) {
        console.error("Gagal memuat data mahasiswa.");
    }
}

document.getElementById('mhsForm').addEventListener('submit', async function(e) {
    e.preventDefault();
    const id = document.getElementById('mhsId').value;
    const nama = document.getElementById('nama').value;
    const nim = document.getElementById('nim').value;
    const jurusan = document.getElementById('jurusan').value;
    const token = localStorage.getItem('jwt_token');

    const method = id ? 'PUT' : 'POST';
    const url = id ? `${API_URL}/mahasiswa/${id}` : `${API_URL}/mahasiswa`;

    try {
        const res = await fetch(url, {
            method: method,
            headers: {
                'Content-Type': 'application/json',
                'Authorization': `Bearer ${token}`
            },
            body: JSON.stringify({ nama, nim, jurusan })
        });

        const data = await res.json();
        if (res.ok) {
            closeModal();
            loadMahasiswa();
        } else {
            alert(data.error || "Gagal memproses data.");
        }
    } catch(err) {
        alert("Terjadi kesalahan.");
    }
});

async function deleteMahasiswa(id) {
    if(!confirm("Yakin ingin menghapus record ini?")) return;
    const token = localStorage.getItem('jwt_token');

    try {
        const res = await fetch(`${API_URL}/mahasiswa/${id}`, {
            method: 'DELETE',
            headers: { 'Authorization': `Bearer ${token}` }
        });
        if(res.ok) {
            loadMahasiswa();
        } else {
            const data = await res.json();
            alert(data.error);
        }
    } catch(err) {
        alert("Gagal menghapus data.");
    }
}

function logout() {
    localStorage.removeItem('jwt_token');
    window.location.href = '../login/login.php';
}

function openAddModal() {
    document.getElementById('modalTitle').innerText = "Tambah Mahasiswa";
    document.getElementById('mhsForm').reset();
    document.getElementById('mhsId').value = '';
    document.getElementById('crudModal').style.display = 'block';
}
function openEditModal(id, nama, nim, jurusan) {
    document.getElementById('modalTitle').innerText = "Ubah Data Mahasiswa";
    document.getElementById('mhsId').value = id;
    document.getElementById('nama').value = nama;
    document.getElementById('nim').value = nim;
    document.getElementById('jurusan').value = jurusan;
    document.getElementById('crudModal').style.display = 'block';
}
function closeModal() {
    document.getElementById('crudModal').style.display = 'none';
}

checkToken();
loadMahasiswa();