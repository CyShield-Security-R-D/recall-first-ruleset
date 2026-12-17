<?php

// CodeIgniter 3 config/config.php

// ruleid: vygl.php.codeigniter.hardcoded-encryption-key
$config['encryption_key'] = 'a1b2c3d4e5f6a7b8c9d0e1f2a3b4c5d6';

// CodeIgniter 4 app/Config/Encryption.php
class Encryption extends BaseConfig
{
    // ruleid: vygl.php.codeigniter.hardcoded-encryption-key
    public $key = 'hex2bin:0123456789abcdef0123456789abcdef';
}

// ok: vygl.php.codeigniter.hardcoded-encryption-key
$config['encryption_key'] = getenv('CI_ENCRYPTION_KEY');

class EncryptionSafe extends BaseConfig
{
    // ok: vygl.php.codeigniter.hardcoded-encryption-key
    public $key = '';
}
