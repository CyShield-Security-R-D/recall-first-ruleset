<?php

class DownloadVerifier
{
    public function matchesManifest(string $blob, string $expected): bool
    {
        // ruleid: vygl.php.crypto.md5-loose-equality
        return md5($blob) == $expected;
    }

    public function fileChanged(string $path, array $manifest): bool
    {
        // ruleid: vygl.php.crypto.md5-loose-equality
        return $manifest[$path] != md5_file($path);
    }

    public function webhookAuthentic(string $body, string $sentSignature, string $key): bool
    {
        // ruleid: vygl.php.crypto.md5-loose-equality
        if (hash_hmac('sha256', $body, $key) == $sentSignature) {
            return true;
        }
        return false;
    }

    public function tokenValid(array $row, string $candidate): bool
    {
        $storedDigest = $row['token_digest'];
        // todoruleid: vygl.php.crypto.md5-loose-equality
        return $storedDigest == $candidate;
    }

    public function matchesManifestStrict(string $blob, string $expected): bool
    {
        // ok: vygl.php.crypto.md5-loose-equality
        return md5($blob) === $expected;
    }

    public function webhookAuthenticSafe(string $body, string $sentSignature, string $key): bool
    {
        // ok: vygl.php.crypto.md5-loose-equality
        return hash_equals(hash_hmac('sha256', $body, $key), $sentSignature);
    }

    public function hasDigest(array $row): bool
    {
        $storedDigest = $row['token_digest'] ?? null;
        // ok: vygl.php.crypto.md5-loose-equality
        return $storedDigest != null;
    }

    public function sameAttempt(int $attempt, int $limit): bool
    {
        // ok: vygl.php.crypto.md5-loose-equality
        return $attempt == $limit;
    }
}
