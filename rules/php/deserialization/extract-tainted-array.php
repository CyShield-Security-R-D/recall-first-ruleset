<?php

function render_booking_form(): void
{
    // ruleid: vygl.php.deserialization.extract-tainted-array
    extract($_POST);
    include __DIR__ . '/views/booking.phtml';
}

function apply_filters_from_query(): array
{
    $filters = $_GET['filters'];
    // ruleid: vygl.php.deserialization.extract-tainted-array
    extract($filters, EXTR_OVERWRITE);
    return compact('city', 'nights');
}

function merge_preferences(array $defaults): void
{
    $prefs = $defaults;
    $prefs['saved'] = $_COOKIE['booking_prefs'];
    // ruleid: vygl.php.deserialization.extract-tainted-array
    extract($prefs, EXTR_PREFIX_ALL, 'pref');
}

function render_confirmation(int $bookingId): void
{
    $view = ['booking' => load_booking($bookingId), 'currency' => 'EUR'];
    // ok: vygl.php.deserialization.extract-tainted-array
    extract($view);
    include __DIR__ . '/views/confirmation.phtml';
}

function prefill_without_clobbering(): void
{
    $city = 'Lisbon';
    // ok: vygl.php.deserialization.extract-tainted-array
    extract($_REQUEST, EXTR_SKIP);
    echo htmlspecialchars($city);
}

function read_one_field(): string
{
    // ok: vygl.php.deserialization.extract-tainted-array
    $nights = filter_input(INPUT_POST, 'nights', FILTER_VALIDATE_INT);
    return (string) $nights;
}
