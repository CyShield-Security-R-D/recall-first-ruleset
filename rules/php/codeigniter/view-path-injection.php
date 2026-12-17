<?php

class TemplateController extends CI_Controller
{
    public function render()
    {
        $page = $this->input->get('page');

        // ruleid: vygl.php.codeigniter.view-path-injection
        $this->load->view($page);
    }

    public function show()
    {
        $tpl = $this->uri->segment(3);

        // ruleid: vygl.php.codeigniter.view-path-injection
        $this->load->file($tpl);
    }

    public function ci4()
    {
        $name = $this->request->getGet('view');

        // ruleid: vygl.php.codeigniter.view-path-injection
        return view($name);
    }

    public function readFile()
    {
        $name = $this->input->get('file');

        // ruleid: vygl.php.codeigniter.view-path-injection
        $data = file_get_contents(APPPATH . 'data/' . $name);
    }

    public function openFile()
    {
        $name = $this->input->post('log');

        // ruleid: vygl.php.codeigniter.view-path-injection
        $fh = fopen(APPPATH . 'logs/' . $name, 'r');
    }

    public function deleteFile()
    {
        $file = $this->request->getPost('file');

        // ruleid: vygl.php.codeigniter.view-path-injection
        unlink(APPPATH . 'uploads/' . $file);
    }

    public function writeFile()
    {
        $path = $this->input->get_post('path');

        // ruleid: vygl.php.codeigniter.view-path-injection
        file_put_contents(APPPATH . 'data/' . $path, 'data');
    }

    public function cookieSource()
    {
        $pref = $this->input->cookie('theme');

        // ruleid: vygl.php.codeigniter.view-path-injection
        return view('themes/' . $pref);
    }

    public function serverSource()
    {
        // ruleid: vygl.php.codeigniter.view-path-injection
        return view($_SERVER['PATH_INFO']);
    }

    public function getSource()
    {
        // ruleid: vygl.php.codeigniter.view-path-injection
        return view($_GET['page']);
    }

    public function includeFile()
    {
        $tpl = $this->input->get('tpl');

        // ruleid: vygl.php.codeigniter.view-path-injection
        include APPPATH . 'views/' . $tpl . '.php';
    }

    public function safeAllowlist()
    {
        $pages = ['home' => 'pages/home', 'about' => 'pages/about'];
        $page = $pages[$this->input->get('page')] ?? 'pages/home';

        // ok: vygl.php.codeigniter.view-path-injection
        $this->load->view($page);
    }

    public function safeStatic()
    {
        // ok: vygl.php.codeigniter.view-path-injection
        $this->load->view('dashboard');
    }

    public function safeBasename()
    {
        $name = basename($this->input->get('file'));

        // ok: vygl.php.codeigniter.view-path-injection
        $data = file_get_contents(APPPATH . 'data/' . $name);
    }
}
