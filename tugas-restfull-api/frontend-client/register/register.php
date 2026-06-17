<!DOCTYPE html>
<html lang="id">
<head>
    <meta charset="UTF-8">
    <title>Sistem Registrasi Akademik</title>
    <link rel="stylesheet" href="register.css?v=2">
</head>
<body>
    <div class="register-container">
        <h3>DAFTAR ADMIN BARU</h3>
        <div id="alertBox" class="alert"></div>
        <form id="registerForm">
            <div class="form-group">
                <label>Username</label>
                <input type="text" id="username" required>
            </div>
            <div class="form-group">
                <label>Email Address</label>
                <input type="email" id="email" required>
            </div>
            <div class="form-group">
                <label>Password</label>
                <input type="password" id="password" required>
            </div>
            <button type="submit">Daftarkan Admin</button>
        </form>
        <div class="link-zone">Sudah mendaftar? <a href="../login/login.php">Login</a></div>
    </div>
    <script src="register.js"></script>
</body>
</html>