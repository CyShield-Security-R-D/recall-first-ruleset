<?php

class CatalogueFeedUploader
{
    public function pushLegacy(string $server, string $account, string $secret, string $csv): bool
    {
        // ruleid: vygl.php.crypto.ftp-cleartext
        $channel = ftp_connect($server, 21, 30);
        // ruleid: vygl.php.crypto.ftp-cleartext
        if (!ftp_login($channel, $account, $secret)) {
            return false;
        }
        $sent = ftp_put($channel, 'incoming/catalogue.csv', $csv, FTP_BINARY);
        ftp_close($channel);
        return $sent;
    }

    public function pushOverSsh(string $server, string $account, string $keyFile, string $csv): bool
    {
        // ok: vygl.php.crypto.ftp-cleartext
        $session = ssh2_connect($server, 22);
        // ok: vygl.php.crypto.ftp-cleartext
        ssh2_auth_pubkey_file($session, $account, $keyFile . '.pub', $keyFile);
        // ok: vygl.php.crypto.ftp-cleartext
        return ssh2_scp_send($session, $csv, '/incoming/catalogue.csv', 0640);
    }

    public function openImplicitTls(string $server)
    {
        // ok: vygl.php.crypto.ftp-cleartext
        return ftp_ssl_connect($server, 990, 30);
    }
}
