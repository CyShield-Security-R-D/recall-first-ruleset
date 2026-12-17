<?php

class ThumbnailWorker
{
    public function identify(string $upload): string
    {
        // ruleid: vygl.php.code-injection.backtick-shell-exec
        $info = `identify -format "%wx%h" $upload`;
        return trim((string) $info);
    }

    public function freeSpace(): string
    {
        // ruleid: vygl.php.code-injection.backtick-shell-exec
        return (string) `df -h /var/spool/thumbs`;
    }

    public function purge(string $jobId): void
    {
        // ruleid: vygl.php.code-injection.backtick-shell-exec
        `rm -rf /var/spool/thumbs/{$jobId}`;
    }

    public function dimensions(string $upload): array
    {
        // ok: vygl.php.code-injection.backtick-shell-exec
        $size = getimagesize($upload);
        return [$size[0], $size[1]];
    }

    public function helpText(): string
    {
        // ok: vygl.php.code-injection.backtick-shell-exec
        return 'Wrap file names in `backticks` when quoting them in tickets.';
    }

    public function removeJobDir(string $jobId): bool
    {
        // ok: vygl.php.code-injection.backtick-shell-exec
        return rmdir('/var/spool/thumbs/' . basename($jobId));
    }
}
