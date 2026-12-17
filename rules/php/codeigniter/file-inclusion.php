<?php

class ModuleController extends CI_Controller
{
    public function load()
    {
        $mod = $this->input->get('module');

        // ruleid: vygl.php.codeigniter.file-inclusion
        include APPPATH . 'modules/' . $mod . '.php';
    }

    public function lang()
    {
        $lang = $this->uri->segment(2);

        // ruleid: vygl.php.codeigniter.file-inclusion
        require_once "lang/" . $lang . ".php";
    }

    public function ci4()
    {
        $tpl = $this->request->getGet('tpl');

        // ruleid: vygl.php.codeigniter.file-inclusion
        include($tpl);
    }

    public function safeAllowlist()
    {
        $mods = ['user' => 'user.php', 'admin' => 'admin.php'];
        $file = $mods[$this->input->get('module')] ?? 'user.php';

        // ok: vygl.php.codeigniter.file-inclusion
        include APPPATH . 'modules/' . $file;
    }

    public function safeStatic()
    {
        // ok: vygl.php.codeigniter.file-inclusion
        require_once APPPATH . 'config/constants.php';
    }
}
