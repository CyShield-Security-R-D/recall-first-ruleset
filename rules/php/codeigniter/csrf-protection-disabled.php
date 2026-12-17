<?php

// CodeIgniter 3 config/config.php

// ruleid: vygl.php.codeigniter.csrf-protection-disabled
$config['csrf_protection'] = FALSE;

// ruleid: vygl.php.codeigniter.csrf-protection-disabled
$config["csrf_protection"] = 0;

// CodeIgniter 4 app/Config/Security.php
class Security extends BaseConfig
{
    // ruleid: vygl.php.codeigniter.csrf-protection-disabled
    public $CSRFProtection = 'none';
}

// ok: vygl.php.codeigniter.csrf-protection-disabled
$config['csrf_protection'] = TRUE;

class SecuritySafe extends BaseConfig
{
    // ok: vygl.php.codeigniter.csrf-protection-disabled
    public $CSRFProtection = 'session';
}
