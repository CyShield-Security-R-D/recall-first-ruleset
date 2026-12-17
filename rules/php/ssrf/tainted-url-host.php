<?php

function fetch_tile_from_mirror(): string
{
    // ruleid: vygl.php.ssrf.tainted-url-host
    $tileUrl = 'https://' . $_GET['mirror'] . '/tiles/12/2048/1361.png';
    return file_get_contents($tileUrl);
}

function ping_callback(): void
{
    // ruleid: vygl.php.ssrf.tainted-url-host
    $curl = curl_init("http://" . $_POST['callback_host'] . "/hooks/ready");
    curl_exec($curl);
}

function load_region_feed(): string
{
    // ruleid: vygl.php.ssrf.tainted-url-host
    $feed = sprintf('https://%s.maps.example/feed.json', $_COOKIE['region']);
    return file_get_contents($feed);
}

function fetch_tile_fixed_host(): string
{
    // ok: vygl.php.ssrf.tainted-url-host
    $tileUrl = 'https://tiles.maps.example/12/' . rawurlencode($_GET['column']) . '.png';
    return file_get_contents($tileUrl);
}

function load_feed_fixed_host(): string
{
    // ok: vygl.php.ssrf.tainted-url-host
    $feed = sprintf('https://feeds.maps.example/%s/feed.json', rawurlencode($_GET['region']));
    return file_get_contents($feed);
}

function load_allowlisted_mirror(array $mirrors): string
{
    $host = $mirrors[(int) $_GET['mirror_index']] ?? 'tiles.maps.example';
    // ok: vygl.php.ssrf.tainted-url-host
    return file_get_contents('https://' . $host . '/status.json');
}
