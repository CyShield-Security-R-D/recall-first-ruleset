<?php

function directory_handle(string $uri)
{
    $link = ldap_connect($uri);
    ldap_set_option($link, LDAP_OPT_PROTOCOL_VERSION, 3);
    return $link;
}

function probe_directory(string $uri): bool
{
    $link = directory_handle($uri);
    // ruleid: vygl.php.auth.ldap-bind-anonymous
    return ldap_bind($link);
}

function bind_as_reader(string $uri, string $readerDn): bool
{
    $link = directory_handle($uri);
    // ruleid: vygl.php.auth.ldap-bind-anonymous
    return ldap_bind($link, $readerDn);
}

function bind_with_null(string $uri, string $readerDn)
{
    $link = directory_handle($uri);
    // ruleid: vygl.php.auth.ldap-bind-anonymous
    return ldap_bind_ext($link, $readerDn, null);
}

function bind_with_blank(string $uri, string $staffDn): bool
{
    $link = directory_handle($uri);
    // ruleid: vygl.php.auth.ldap-bind-anonymous
    return ldap_bind($link, $staffDn, "");
}

function bind_staff(string $uri, string $staffDn, string $staffPassword): bool
{
    if ($staffPassword === '') {
        return false;
    }
    $link = directory_handle($uri);
    // ok: vygl.php.auth.ldap-bind-anonymous
    return ldap_bind($link, $staffDn, $staffPassword);
}

function bind_service(string $uri)
{
    $link = directory_handle($uri);
    // ok: vygl.php.auth.ldap-bind-anonymous
    return ldap_bind_ext($link, getenv('LDAP_SERVICE_DN'), getenv('LDAP_SERVICE_PASSWORD'));
}

function close_directory($link): void
{
    // ok: vygl.php.auth.ldap-bind-anonymous
    ldap_unbind($link);
}
