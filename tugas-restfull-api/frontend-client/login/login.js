const API_URL = "http://127.0.0.1:5000/api";

document.getElementById('loginForm').addEventListener('submit', async function(e) {
    e.preventDefault();
    const email = document.getElementById('email').value;
    const password = document.getElementById('password').value;
    const alertBox = document.getElementById('alertBox');

    try {
        const res = await fetch(`${API_URL}/login`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ email, password })
        });
        const data = await res.json();

        if (res.status === 200) {
            localStorage.setItem('jwt_token', data.access_token);
            window.location.href = '../dashboard/dashboard.php';
        } else {
            alertBox.innerText = data.error;
            alertBox.style.display = "block";
        }
    } catch(err) {
        alert("Koneksi gagal! Silakan jalankan backend Python Anda terlebih dahulu.");
    }
});