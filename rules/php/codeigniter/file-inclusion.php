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

    // A registry / container / cache accessor is not request data.
    public function ci4NonRequestReceiver()
    {
        $tpl = $this->registry->getGet('tpl');

        // ok: vygl.php.codeigniter.file-inclusion
        include($tpl);
    }

    // A request object held in a local under another name is still request data.
    public function ci4RequestHeldInLocal()
    {
        $held = $this->requestStack->getCurrentRequest();

        $tpl = $held->getGet('tpl');

        // ruleid: vygl.php.codeigniter.file-inclusion
        include($tpl);
    }

    // So is the request resolved from the container by its service name.
    public function ci4RequestFromContainer()
    {
        $tpl = app('request')->getGet('tpl');

        // ruleid: vygl.php.codeigniter.file-inclusion
        include($tpl);
    }

    // A local assigned from something that is not a request stays untracked.
    public function ci4RegistryHeldInLocal()
    {
        $held = $this->registry;

        $tpl = $held->getGet('tpl');

        // ok: vygl.php.codeigniter.file-inclusion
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
