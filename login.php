<?php
include 'config.php';

if(isset($_POST['login'])) {

    $email = $_POST['email'];
    $password = $_POST['password'];

    $sql = "SELECT * FROM users WHERE email='$email'";
    $result = mysqli_query($conn, $sql);

    if(mysqli_num_rows($result) > 0) {
        $user = mysqli_fetch_assoc($result);

        if(password_verify($password, $user['password'])) {
            $_SESSION['user_id'] = $user['id'];
$_SESSION['fullname'] = $user['fullname'];
$_SESSION['role'] = $user['role'];
            header("Location: dashboard.php");
        } else {
            $error = "Wrong Password!";
        }
    } else {
        $error = "User not found!";
    }
}
?>

<!DOCTYPE html>
<html>
<head>
<title>GYM Login</title>
<link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.2/dist/css/bootstrap.min.css" rel="stylesheet">
<style>
body {
    background: linear-gradient(to right, #000000, #1f1f1f);
    color: white;
}
.card {
    border-radius: 15px;
}
</style>
</head>
<body class="d-flex align-items-center justify-content-center vh-100">

<div class="card p-4 bg-dark text-white" style="width: 400px;">
    <h2 class="text-center mb-4">🏋️ GYM Login</h2>

    <?php if(isset($error)) echo "<div class='alert alert-danger'>$error</div>"; ?>

    <form method="POST">
        <input type="email" name="email" class="form-control mb-3" placeholder="Email" required>
        <input type="password" name="password" class="form-control mb-3" placeholder="Password" required>
        <button type="submit" name="login" class="btn btn-danger w-100">Login</button>
    </form>

    <div class="text-center mt-3">
        <a href="register.php" class="text-warning">Create Account</a><br>
        <a href="forgot_password.php" class="text-info">Forgot Password?</a>
    </div>
</div>

</body>
</html>