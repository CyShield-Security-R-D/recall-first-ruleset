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

    // A registry / container / cache accessor is not request data.
    public function ci4NonRequestReceiver()
    {
        $ref = $this->registry->getGet('ref');

        // ok: vygl.php.codeigniter.header-injection
        $this->response->setHeader('X-Ref', $ref);
    }

    // A request object held in a local under another name is still request data.
    public function ci4RequestHeldInLocal()
    {
        $held = $this->requestStack->getCurrentRequest();

        $ref = $held->getGet('ref');

        // ruleid: vygl.php.codeigniter.header-injection
        $this->response->setHeader('X-Ref', $ref);
    }

    // So is the request resolved from the container by its service name.
    public function ci4RequestFromContainer()
    {
        $ref = app('request')->getGet('ref');

        // ruleid: vygl.php.codeigniter.header-injection
        $this->response->setHeader('X-Ref', $ref);
    }

    // A local assigned from something that is not a request stays untracked.
    public function ci4RegistryHeldInLocal()
    {
        $held = $this->registry;

        $ref = $held->getGet('ref');

        // ok: vygl.php.codeigniter.header-injection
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
