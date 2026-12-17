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

    public function safeAllowlist()
    {
        $handlers = ['sum' => 'doSum', 'avg' => 'doAvg'];
        $fn = $handlers[$this->input->post('fn')] ?? 'doSum';

        // ok: vygl.php.codeigniter.code-injection-eval
        call_user_func($fn, 'arg');
    }
}
