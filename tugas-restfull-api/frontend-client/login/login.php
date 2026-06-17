<!DOCTYPE html>
<html lang="id">
<head>
    <meta charset="UTF-8">
    <title>Login Akademik</title>
    <link rel="stylesheet" href="login.css?v=1">
</head>
<body>
    <div class="login-container">
        <h3>LOGIN</h3>
        <div id="alertBox" class="alert"></div>
        <form id="loginForm">
            <div class="form-group">
                <label>Email Address</label>
                <input type="email" id="email" required>
            </div>
            <div class="form-group">
                <label>Password</label>
                <input type="password" id="password" required>
            </div>
            <button type="submit">Masuk</button>
        </form>
        <div class="link-zone">Belum memiliki akses? <a href="../register/register.php">Buat akun baru</a></div>
    </div>
    <script src="login.js"></script>
</body>
</html>