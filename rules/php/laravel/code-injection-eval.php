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

    // A parameter declared with a request type is request data under any name.
    public function computeTypedOtherName(Request $incoming)
    {
        $expr = $incoming->input('expr');

        // ruleid: vygl.php.laravel.code-injection-eval
        eval('$result = ' . $expr . ';');

        return $result;
    }

    // A registry / container / cache accessor is not request data.
    public function computeNonRequestReceiver(Request $request)
    {
        $expr = $this->registry->input('expr');

        // ok: vygl.php.laravel.code-injection-eval
        eval('$result = ' . $expr . ';');

        return $result;
    }

    // A request object held in a local under another name is still request data.
    public function computeRequestHeldInLocal(Request $request)
    {
        $held = $this->requestStack->getCurrentRequest();

        $expr = $held->input('expr');

        // ruleid: vygl.php.laravel.code-injection-eval
        eval('$result = ' . $expr . ';');

        return $result;
    }

    // So is the request resolved from the container by its service name.
    public function computeRequestFromContainer(Request $request)
    {
        $expr = app('request')->input('expr');

        // ruleid: vygl.php.laravel.code-injection-eval
        eval('$result = ' . $expr . ';');

        return $result;
    }

    // A local assigned from something that is not a request stays untracked.
    public function computeRegistryHeldInLocal(Request $request)
    {
        $held = $this->registry;

        $expr = $held->input('expr');

        // ok: vygl.php.laravel.code-injection-eval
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
