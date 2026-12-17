<?php

function pdo_echo(PDO $pdo)
{
    $stmt = $pdo->query("SELECT name FROM users WHERE id = 1");
    $row = $stmt->fetch(PDO::FETCH_ASSOC);

    // ruleid: vygl.php.pdo-mysqli.db-result-reflected-xss
    echo $row['name'];
}

function mysqli_echo($conn)
{
    $res = mysqli_query($conn, "SELECT bio FROM profiles WHERE id = 1");
    $row = mysqli_fetch_assoc($res);

    // ruleid: vygl.php.pdo-mysqli.db-result-reflected-xss
    echo "<p>" . $row['bio'] . "</p>";
}

function mysqli_oo_printf($conn)
{
    $res = $conn->query("SELECT title FROM posts WHERE id = 1");
    $row = $res->fetch_object();

    // ruleid: vygl.php.pdo-mysqli.db-result-reflected-xss
    printf("<h1>%s</h1>", $row->title);
}

function pdo_fetch_all(PDO $pdo)
{
    $stmt = $pdo->query("SELECT comment FROM comments");
    $rows = $stmt->fetchAll(PDO::FETCH_ASSOC);

    foreach ($rows as $r) {
        // ruleid: vygl.php.pdo-mysqli.db-result-reflected-xss
        echo $r['comment'];
    }
}

function mysqli_fetch_all_sink($conn)
{
    $res = mysqli_query($conn, "SELECT tag FROM tags");
    $rows = mysqli_fetch_all($res, MYSQLI_ASSOC);

    foreach ($rows as $r) {
        // ruleid: vygl.php.pdo-mysqli.db-result-reflected-xss
        echo $r['tag'];
    }
}

function pdo_die_sink(PDO $pdo)
{
    $stmt = $pdo->query("SELECT error FROM errors WHERE id = 1");
    $row = $stmt->fetch(PDO::FETCH_ASSOC);

    // ruleid: vygl.php.pdo-mysqli.db-result-reflected-xss
    die($row['error']);
}

function pdo_vprintf_sink(PDO $pdo)
{
    $stmt = $pdo->query("SELECT username FROM users WHERE id = 1");
    $col = $stmt->fetchColumn();

    // ruleid: vygl.php.pdo-mysqli.db-result-reflected-xss
    vprintf("<p>%s</p>", [$col]);
}

function pdo_echo_safe(PDO $pdo)
{
    $stmt = $pdo->query("SELECT name FROM users WHERE id = 1");
    $row = $stmt->fetch(PDO::FETCH_ASSOC);

    // ok: vygl.php.pdo-mysqli.db-result-reflected-xss
    echo htmlspecialchars($row['name'], ENT_QUOTES, 'UTF-8');
}

function echo_static()
{
    // ok: vygl.php.pdo-mysqli.db-result-reflected-xss
    echo "<p>Welcome</p>";
}
