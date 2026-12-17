<?php
// Fixture simulates Twig template snippets embedded as PHP strings.
// The regex rule matches against the raw text content.

// ruleid: vygl.php.symfony.twig-raw-xss
$t1 = "{{ user.name|raw }}";

// ruleid: vygl.php.symfony.twig-raw-xss
$t2 = "{{ comment.body | raw }}";

// ruleid: vygl.php.symfony.twig-raw-xss
$t3 = "{% autoescape false %}{{ content }}{% endautoescape %}";

// ruleid: vygl.php.symfony.twig-raw-xss
$t4 = "{{ product.description|striptags|raw }}";

// ok: vygl.php.symfony.twig-raw-xss
$t5 = "{{ user.name }}";

// ok: vygl.php.symfony.twig-raw-xss
$t6 = "{{ comment.body|e }}";

// ok: vygl.php.symfony.twig-raw-xss
$t7 = "{% autoescape true %}{{ content }}{% endautoescape %}";
