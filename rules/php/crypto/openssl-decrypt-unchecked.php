<?php

class LicenceReader
{
    private string $key;

    public function unpack(string $blob, string $nonce): array
    {
        // ruleid: vygl.php.crypto.openssl-decrypt-unchecked
        $json = openssl_decrypt($blob, 'aes-256-gcm', $this->key, 0, $nonce);
        return json_decode($json, true);
    }

    public function holder(string $blob, string $nonce)
    {
        // ruleid: vygl.php.crypto.openssl-decrypt-unchecked
        return openssl_decrypt($blob, 'aes-256-ctr', $this->key, 0, $nonce);
    }

    public function looselyChecked(string $blob, string $nonce): string
    {
        // ruleid: vygl.php.crypto.openssl-decrypt-unchecked
        $text = openssl_decrypt($blob, 'aes-256-ctr', $this->key, 0, $nonce);
        if (!$text) {
            return '';
        }
        return $text;
    }

    public function unpackChecked(string $blob, string $nonce): array
    {
        // ok: vygl.php.crypto.openssl-decrypt-unchecked
        $json = openssl_decrypt($blob, 'aes-256-gcm', $this->key, 0, $nonce);
        if ($json === false) {
            throw new RuntimeException('licence blob could not be decrypted');
        }
        return json_decode($json, true);
    }

    public function holderChecked(string $blob, string $nonce): ?string
    {
        // ok: vygl.php.crypto.openssl-decrypt-unchecked
        $name = openssl_decrypt($blob, 'aes-256-ctr', $this->key, 0, $nonce);
        if (false !== $name && $name !== '') {
            return $name;
        }
        return null;
    }

    public function asserted(string $blob, string $nonce): string
    {
        // ok: vygl.php.crypto.openssl-decrypt-unchecked
        $text = openssl_decrypt($blob, 'aes-256-ctr', $this->key, 0, $nonce);
        assert($text !== false);
        return $text;
    }
}
