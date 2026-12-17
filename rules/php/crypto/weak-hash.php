<?php

class AvatarCache
{
    public function keyFor(string $email): string
    {
        // ruleid: vygl.php.crypto.weak-hash
        return md5(strtolower(trim($email)));
    }

    public function storePin(string $pin, string $salt): string
    {
        // ruleid: vygl.php.crypto.weak-hash
        return sha1($salt . $pin);
    }

    public function fingerprint(string $imagePath): string
    {
        // ruleid: vygl.php.crypto.weak-hash
        return hash_file('md5', $imagePath);
    }

    public function sign(string $payload, string $key): string
    {
        // ruleid: vygl.php.crypto.weak-hash
        return hash_hmac("sha1", $payload, $key);
    }

    public function obscure(string $nickname): string
    {
        // ruleid: vygl.php.crypto.weak-hash
        return str_rot13($nickname);
    }

    public function cookieName(): string
    {
        // ok: vygl.php.crypto.weak-hash
        return 'avatar_' . sha1(static::class);
    }

    public function storePinSafely(string $pin): string
    {
        // ok: vygl.php.crypto.weak-hash
        return password_hash($pin, PASSWORD_ARGON2ID);
    }

    public function strongFingerprint(string $imagePath): string
    {
        // ok: vygl.php.crypto.weak-hash
        return hash_file('sha256', $imagePath);
    }

    public function strongSign(string $payload, string $key): string
    {
        // ok: vygl.php.crypto.weak-hash
        return hash_hmac('sha3-256', $payload, $key);
    }
}
