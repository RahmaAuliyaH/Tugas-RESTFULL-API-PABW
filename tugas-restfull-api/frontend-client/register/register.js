const API_URL = "http://127.0.0.1:5000/api";

document.getElementById('registerForm').addEventListener('submit', async function(e) {
    e.preventDefault();
    const username = document.getElementById('username').value;
    const email = document.getElementById('email').value;
    const password = document.getElementById('password').value;
    const alertBox = document.getElementById('alertBox');

    try {
        const res = await fetch(`${API_URL}/register`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ username, email, password }) 
        });
        const data = await res.json();

        if (res.status === 201) {
            alertBox.innerText = data.message;
            alertBox.className = "alert success";
            alertBox.style.display = "block";
            setTimeout(() => window.location.href = '../login/login.php', 1500);
        } else {
            alertBox.innerText = data.error;
            alertBox.className = "alert danger";
            alertBox.style.display = "block";
        }
    } catch (err) {
        alert("Gagal menghubungi server Python.");
    }
});