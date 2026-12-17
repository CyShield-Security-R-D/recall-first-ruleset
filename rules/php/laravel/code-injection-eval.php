<?php

namespace App\Http\Controllers;

use Illuminate\Http\Request;

class CalcController extends Controller
{
    public function compute(Request $request)
    {
        $expr = $request->input('expr');

        // ruleid: vygl.php.laravel.code-injection-eval
        eval('$result = ' . $expr . ';');

        return $result;
    }

    public function dispatch(Request $request)
    {
        $fn = $request->query('callback');

        // ruleid: vygl.php.laravel.code-injection-eval
        return call_user_func($fn, 'arg');
    }

    public function legacy(Request $request)
    {
        // ruleid: vygl.php.laravel.code-injection-eval
        $f = create_function('$x', 'return ' . $request->get('body') . ';');

        return $f(1);
    }

    public function safeMap(Request $request)
    {
        $ops = ['add' => fn ($a, $b) => $a + $b, 'sub' => fn ($a, $b) => $a - $b];
        $op = $ops[$request->input('op')] ?? $ops['add'];

        // ok: vygl.php.laravel.code-injection-eval
        return $op(2, 3);
    }
}
