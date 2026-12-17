<?php

class ToolsController extends CI_Controller
{
    public function ping()
    {
        $host = $this->input->get('host');

        // ruleid: vygl.php.codeigniter.command-injection
        $out = shell_exec("ping -c 1 " . $host);

        echo html_escape($out);
    }

    public function convert()
    {
        $file = $this->input->post('file');

        // ruleid: vygl.php.codeigniter.command-injection
        exec("convert " . $file . " out.png");
    }

    public function ci4Get()
    {
        $name = $this->request->getGet('name');

        // ruleid: vygl.php.codeigniter.command-injection
        system("whois " . $name);
    }

    public function ci4Post()
    {
        $val = $this->request->getPost('val');

        // ruleid: vygl.php.codeigniter.command-injection
        passthru("ls " . $val);
    }

    public function ci4Var()
    {
        $q = $this->request->getVar('q');

        // ruleid: vygl.php.codeigniter.command-injection
        $fh = popen("grep " . $q . " /var/log/app.log", "r");
    }

    public function ci4Cookie()
    {
        $tok = $this->request->getCookie('token');

        // ruleid: vygl.php.codeigniter.command-injection
        exec("validate " . $tok);
    }

    public function pcntlSink()
    {
        $bin = $this->input->get('bin');

        // ruleid: vygl.php.codeigniter.command-injection
        pcntl_exec($bin, []);
    }

    public function serverSource()
    {
        $ua = $_SERVER['HTTP_USER_AGENT'];

        // ruleid: vygl.php.codeigniter.command-injection
        exec("log-ua " . $ua);
    }

    public function safeEscaped()
    {
        $host = $this->input->get('host');

        // ok: vygl.php.codeigniter.command-injection
        $out = shell_exec("ping -c 1 " . escapeshellarg($host));
    }

    public function safeStatic()
    {
        // ok: vygl.php.codeigniter.command-injection
        exec("uptime");
    }

    public function safeIntval()
    {
        $id = intval($this->input->get('id'));
        // ok: vygl.php.codeigniter.command-injection
        exec("lookup-id " . $id);
    }
}
