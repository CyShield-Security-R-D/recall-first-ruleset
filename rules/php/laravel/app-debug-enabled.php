<?php

// ruleid: vygl.php.laravel.app-debug-enabled
$configTrue = ['name' => 'Laravel', 'debug' => true, 'env' => 'production'];

// ruleid: vygl.php.laravel.app-debug-enabled
$configEnvTrue = ['debug' => env('APP_DEBUG', true)];

// ok: vygl.php.laravel.app-debug-enabled
$configEnvFalse = ['debug' => env('APP_DEBUG', false)];

// ok: vygl.php.laravel.app-debug-enabled
$configFalse = ['debug' => false];
