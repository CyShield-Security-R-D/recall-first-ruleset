<?php

class CouponCodec
{
    private string $key;

    public function encodeLegacy(string $coupon): string
    {
        // ruleid: vygl.php.php-stdlib.mcrypt-use
        $nonce = mcrypt_create_iv(16, MCRYPT_DEV_URANDOM);
        // ruleid: vygl.php.php-stdlib.mcrypt-use
        $body = mcrypt_encrypt(MCRYPT_RIJNDAEL_128, $this->key, $coupon, MCRYPT_MODE_CBC, $nonce);
        return bin2hex($nonce . $body);
    }

    public function decodeLegacy(string $hex): string
    {
        $raw = hex2bin($hex);
        // ruleid: vygl.php.php-stdlib.mcrypt-use
        return rtrim(mcrypt_decrypt(MCRYPT_RIJNDAEL_128, $this->key, substr($raw, 16), MCRYPT_MODE_CBC, substr($raw, 0, 16)), "\0");
    }

    public function encodeStream(string $coupon, string $nonce): string
    {
        // ruleid: vygl.php.php-stdlib.mcrypt-use
        $module = mcrypt_module_open('blowfish', '', 'cfb', '');
        // ruleid: vygl.php.php-stdlib.mcrypt-use
        mcrypt_generic_init($module, $this->key, $nonce);
        // ruleid: vygl.php.php-stdlib.mcrypt-use
        return mcrypt_generic($module, $coupon);
    }

    public function encode(string $coupon): string
    {
        // ok: vygl.php.php-stdlib.mcrypt-use
        $nonce = random_bytes(SODIUM_CRYPTO_SECRETBOX_NONCEBYTES);
        // ok: vygl.php.php-stdlib.mcrypt-use
        return bin2hex($nonce . sodium_crypto_secretbox($coupon, $nonce, $this->key));
    }

    public function encodeWithOpenssl(string $coupon, string $nonce, &$tag): string
    {
        // ok: vygl.php.php-stdlib.mcrypt-use
        return openssl_encrypt($coupon, 'aes-256-gcm', $this->key, OPENSSL_RAW_DATA, $nonce, $tag);
    }

    public function legacyAvailable(): bool
    {
        // ok: vygl.php.php-stdlib.mcrypt-use
        return extension_loaded('mcrypt');
    }
}
