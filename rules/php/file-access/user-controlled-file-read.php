<?php

const MANUALS_DIR = '/srv/manuals';

function serve_manual_raw(): void
{
    // ruleid: vygl.php.file-access.user-controlled-file-read
    readfile(MANUALS_DIR . '/' . $_GET['manual']);
}

function preview_chapter(): string
{
    $chapter = $_POST['chapter'];
    $target = MANUALS_DIR . "/chapters/$chapter.md";
    // ruleid: vygl.php.file-access.user-controlled-file-read
    return file_get_contents($target);
}

function stream_appendix()
{
    $candidate = MANUALS_DIR . '/' . $_REQUEST['appendix'];
    if (strpos($candidate, MANUALS_DIR) !== 0) {
        return null;
    }
    // ruleid: vygl.php.file-access.user-controlled-file-read
    return fopen($candidate, 'rb');
}

function serve_manual_by_name(): void
{
    // ok: vygl.php.file-access.user-controlled-file-read
    readfile(MANUALS_DIR . '/' . basename($_GET['manual']));
}

function serve_known_edition(): string
{
    $editions = ['2023' => 'edition-2023.pdf', '2024' => 'edition-2024.pdf'];
    $picked = $editions[$_GET['year']] ?? 'edition-2024.pdf';
    // ok: vygl.php.file-access.user-controlled-file-read
    return file_get_contents(MANUALS_DIR . '/' . $picked);
}

function stream_contained_appendix()
{
    $resolved = realpath(MANUALS_DIR . '/' . $_REQUEST['appendix']);
    if ($resolved === false || strpos($resolved, MANUALS_DIR . '/') !== 0) {
        return null;
    }
    // todook: vygl.php.file-access.user-controlled-file-read
    return fopen($resolved, 'rb');
}

function read_changelog(): array
{
    // ok: vygl.php.file-access.user-controlled-file-read
    return file(MANUALS_DIR . '/CHANGELOG.txt', FILE_IGNORE_NEW_LINES);
}
