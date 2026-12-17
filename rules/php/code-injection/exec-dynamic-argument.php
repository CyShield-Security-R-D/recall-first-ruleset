<?php

class BackupRunner
{
    public function dumpDatabase(string $schema): void
    {
        // ruleid: vygl.php.code-injection.exec-dynamic-argument
        exec("mysqldump --single-transaction $schema > /backups/$schema.sql", $lines, $status);
    }

    public function compress(string $archive): string
    {
        // ruleid: vygl.php.code-injection.exec-dynamic-argument
        return (string) shell_exec('xz -9 ' . $archive);
    }

    public function runTool(string $tool, string $target): void
    {
        // ruleid: vygl.php.code-injection.exec-dynamic-argument
        system(escapeshellarg($tool) . ' --verify ' . escapeshellarg($target));
    }

    public function streamListing(string $bucket)
    {
        $command = sprintf('rclone ls remote:%s', $bucket);
        // ruleid: vygl.php.code-injection.exec-dynamic-argument
        return popen($command, 'r');
    }

    public function showQuota(): void
    {
        // ok: vygl.php.code-injection.exec-dynamic-argument
        passthru("df -h /backups");
    }

    public function verify(string $archive): void
    {
        // todook: vygl.php.code-injection.exec-dynamic-argument
        exec('xz --test ' . escapeshellarg($archive), $lines, $status);
    }

    public function checksum(string $archive): string
    {
        // todook: vygl.php.code-injection.exec-dynamic-argument
        return (string) shell_exec("sha256sum -- " . escapeshellarg($archive) . " 2>/dev/null");
    }
}
