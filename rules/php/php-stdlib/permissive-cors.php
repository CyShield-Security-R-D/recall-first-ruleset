<?php

const TRUSTED_ORIGINS = ['https://app.timetable.example', 'https://kiosk.timetable.example'];

function send_departures_open(array $departures): void
{
    // ruleid: vygl.php.php-stdlib.permissive-cors
    header('Access-Control-Allow-Origin: *');
    echo json_encode($departures);
}

function send_platforms_open(array $platforms): void
{
    // ruleid: vygl.php.php-stdlib.permissive-cors
    header("access-control-allow-origin:*", true);
    echo json_encode($platforms);
}

function send_departures_restricted(array $departures): void
{
    $origin = $_SERVER['HTTP_ORIGIN'] ?? '';
    if (in_array($origin, TRUSTED_ORIGINS, true)) {
        // ok: vygl.php.php-stdlib.permissive-cors
        header('Access-Control-Allow-Origin: ' . $origin);
        // ok: vygl.php.php-stdlib.permissive-cors
        header('Vary: Origin');
    }
    echo json_encode($departures);
}

function send_kiosk_only(array $departures): void
{
    // ok: vygl.php.php-stdlib.permissive-cors
    header('Access-Control-Allow-Origin: https://kiosk.timetable.example');
    // ok: vygl.php.php-stdlib.permissive-cors
    header('Access-Control-Allow-Methods: GET, OPTIONS');
    echo json_encode($departures);
}
