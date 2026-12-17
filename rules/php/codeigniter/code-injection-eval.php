<?php

class CalcController extends CI_Controller
{
    public function run()
    {
        $expr = $this->input->get('expr');

        // ruleid: vygl.php.codeigniter.code-injection-eval
        eval("return " . $expr . ";");
    }

    public function dispatch()
    {
        $fn = $this->input->post('fn');

        // ruleid: vygl.php.codeigniter.code-injection-eval
        call_user_func($fn, 'arg');
    }

    public function ci4()
    {
        $code = $this->request->getGet('code');

        // ruleid: vygl.php.codeigniter.code-injection-eval
        assert($code);
    }

    // A registry / container / cache accessor is not request data.
    public function ci4NonRequestReceiver()
    {
        $code = $this->registry->getGet('code');

        // ok: vygl.php.codeigniter.code-injection-eval
        assert($code);
    }

    // A request object held in a local under another name is still request data.
    public function ci4RequestHeldInLocal()
    {
        $held = $this->requestStack->getCurrentRequest();

        $code = $held->getGet('code');

        // ruleid: vygl.php.codeigniter.code-injection-eval
        assert($code);
    }

    // So is the request resolved from the container by its service name.
    public function ci4RequestFromContainer()
    {
        $code = app('request')->getGet('code');

        // ruleid: vygl.php.codeigniter.code-injection-eval
        assert($code);
    }

    // A local assigned from something that is not a request stays untracked.
    public function ci4RegistryHeldInLocal()
    {
        $held = $this->registry;

        $code = $held->getGet('code');

        // ok: vygl.php.codeigniter.code-injection-eval
        assert($code);
    }

    public function safeAllowlist()
    {
        $handlers = ['sum' => 'doSum', 'avg' => 'doAvg'];
        $fn = $handlers[$this->input->post('fn')] ?? 'doSum';

        // ok: vygl.php.codeigniter.code-injection-eval
        call_user_func($fn, 'arg');
    }
}
