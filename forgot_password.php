<?php
include 'config.php';

if(isset($_POST['reset'])) {

    $email = $_POST['email'];
    $newpass = password_hash($_POST['new_password'], PASSWORD_DEFAULT);

    $sql = "UPDATE users SET password='$newpass' WHERE email='$email'";

    if(mysqli_query($conn, $sql)) {
        echo "<div class='alert alert-success'>Password Updated!</div>";
    } else {
        echo "<div class='alert alert-danger'>Error!</div>";
    }
}
?>

<!DOCTYPE html>
<html>
<head>
<title>Reset Password</title>
<link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.2/dist/css/bootstrap.min.css" rel="stylesheet">
</head>
<body class="bg-dark text-white d-flex justify-content-center align-items-center vh-100">

<div class="card p-4 bg-secondary" style="width:400px;">
<h3 class="text-center">Reset Password</h3>

<form method="POST">
<input type="email" name="email" class="form-control mb-3" placeholder="Enter Email" required>
<input type="password" name="new_password" class="form-control mb-3" placeholder="New Password" required>
<button type="submit" name="reset" class="btn btn-warning w-100">Reset</button>
</form>

</div>
</body>
</html>