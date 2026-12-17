<?php
// Fixture stands in for a Blade template (resources/views/profile.blade.php).
// Blade compiles {{ }} to escaped output and {!! !!} to raw/unescaped output.
// The rule is a text regex, so the Blade snippets are embedded as string text.

// ruleid: vygl.php.laravel.blade-unescaped-xss
$raw_bio = "{!! $bio !!}";

// ruleid: vygl.php.laravel.blade-unescaped-xss
$raw_name = "{!! $user->name !!}";

// ok: vygl.php.laravel.blade-unescaped-xss
$safe_bio = "{{ $bio }}";

// ok: vygl.php.laravel.blade-unescaped-xss
$safe_name = "{{ $user->name }}";

// Framework-safe renderers: output is already escaped/sanitized.
// ok: vygl.php.laravel.blade-unescaped-xss
$md = "{!! Str::markdown($content) !!}";

// ok: vygl.php.laravel.blade-unescaped-xss
$md2 = "{!! \Illuminate\Support\Str::markdown($content) !!}";

// ok: vygl.php.laravel.blade-unescaped-xss
$translated = "{!! __('messages.welcome') !!}";

// ok: vygl.php.laravel.blade-unescaped-xss
$escaped = "{!! e($value) !!}";

// Laravel exception-renderer trusted content (framework own templates).
// ok: vygl.php.laravel.blade-unescaped-xss
$title = "{!! $exception->title() !!}";

// ok: vygl.php.laravel.blade-unescaped-xss
$msg = "{!! $exception->message() !!}";

// ok: vygl.php.laravel.blade-unescaped-xss
$prev = "{!! $previous->message() !!}";

// ok: vygl.php.laravel.blade-unescaped-xss
$routeCtx = "{!! $routeParametersContext !!}";

// ok: vygl.php.laravel.blade-unescaped-xss
$query = "{!! $sql !!}";
