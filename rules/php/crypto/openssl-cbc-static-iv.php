<?php

class NoteVault
{
    private string $key;

    public function __construct(string $key)
    {
        $this->key = $key;
    }

    public function sealLegacy(string $note): string
    {
        // ruleid: vygl.php.crypto.openssl-cbc-static-iv
        return openssl_encrypt($note, "aes-256-cbc", $this->key, OPENSSL_RAW_DATA, "0123456789abcdef");
    }

    public function openLegacy(string $sealed)
    {
        $vector = 'fedcba9876543210';
        // ruleid: vygl.php.crypto.openssl-cbc-static-iv
        return openssl_decrypt($sealed, "AES-128-CBC", $this->key, 0, $vector);
    }

    public function sealWithMode(string $note): string
    {
        $mode = "aes-192-cbc";
        $vector = "a1b2c3d4e5f60718";
        // ruleid: vygl.php.crypto.openssl-cbc-static-iv
        return openssl_encrypt($note, $mode, $this->key, 0, $vector);
    }

    public function seal(string $note): string
    {
        $vector = random_bytes(openssl_cipher_iv_length("aes-256-cbc"));
        // ok: vygl.php.crypto.openssl-cbc-static-iv
        $body = openssl_encrypt($note, "aes-256-cbc", $this->key, OPENSSL_RAW_DATA, $vector);
        return base64_encode($vector . $body);
    }

    public function open(string $sealed)
    {
        $raw = base64_decode($sealed);
        // ok: vygl.php.crypto.openssl-cbc-static-iv
        return openssl_decrypt(substr($raw, 16), "aes-256-cbc", $this->key, OPENSSL_RAW_DATA, substr($raw, 0, 16));
    }

    public function sealGcm(string $note, string $nonce, &$tag): string
    {
        // ok: vygl.php.crypto.openssl-cbc-static-iv
        return openssl_encrypt($note, "aes-256-gcm", $this->key, OPENSSL_RAW_DATA, $nonce, $tag);
    }
}
