<?php
include 'config.php';

if(!isset($_SESSION['user_id'])) {
    header("Location: login.php");
    exit();
}
?>

<h2>Welcome <?php echo $_SESSION['fullname']; ?> 🎉</h2>
<a href="logout.php">Logout</a>