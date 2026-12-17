<?php

class DownloadController extends CI_Controller
{
    public function file()
    {
        $name = $this->input->get('filename');

        // ruleid: vygl.php.codeigniter.header-injection
        header("Content-Disposition: attachment; filename=" . $name);
    }

    public function lang()
    {
        $lang = $this->input->post('lang');

        // ruleid: vygl.php.codeigniter.header-injection
        $this->output->set_header("Content-Language: " . $lang);
    }

    public function ci4()
    {
        $ref = $this->request->getGet('ref');

        // ruleid: vygl.php.codeigniter.header-injection
        $this->response->setHeader('X-Ref', $ref);
    }

    public function safeStripped()
    {
        $name = $this->input->get('filename');
        $clean = str_replace(["\r", "\n"], '', $name);

        // ok: vygl.php.codeigniter.header-injection
        header("Content-Disposition: attachment; filename=" . $clean);
    }

    public function safeStatic()
    {
        // ok: vygl.php.codeigniter.header-injection
        header("Content-Type: application/json");
    }
}
