<?php

class PageController extends CI_Controller
{
    public function hello()
    {
        $name = $this->input->get('name');

        // ruleid: vygl.php.codeigniter.view-unescaped-xss
        echo "<h1>Hello " . $name . "</h1>";
    }

    public function greet()
    {
        $msg = $this->input->post('msg');

        // ruleid: vygl.php.codeigniter.view-unescaped-xss
        $this->output->set_output("<div>$msg</div>");
    }

    public function ci4()
    {
        $q = $this->request->getGet('q');

        // ruleid: vygl.php.codeigniter.view-unescaped-xss
        $this->response->setBody("Results for: " . $q);
    }

    public function ci4_cookie()
    {
        $pref = $this->request->getCookie('pref');

        // ruleid: vygl.php.codeigniter.view-unescaped-xss
        echo $pref;
    }

    public function ci4_server()
    {
        $ref = $this->request->getServer('HTTP_REFERER');

        // ruleid: vygl.php.codeigniter.view-unescaped-xss
        printf('<a href="%s">back</a>', $ref);
    }

    public function ci4_post_get()
    {
        $val = $this->input->post_get('q');

        // ruleid: vygl.php.codeigniter.view-unescaped-xss
        die("<p>" . $val . "</p>");
    }

    public function safeEscaped()
    {
        $name = $this->input->get('name');

        // ok: vygl.php.codeigniter.view-unescaped-xss
        echo "<h1>Hello " . html_escape($name) . "</h1>";
    }

    public function safeEsc()
    {
        $msg = $this->input->post('msg');

        // ok: vygl.php.codeigniter.view-unescaped-xss
        echo esc($msg);
    }

    public function safeInt()
    {
        $id = $this->request->getGet('id');

        // ok: vygl.php.codeigniter.view-unescaped-xss
        echo intval($id);
    }

    public function safeStatic()
    {
        // ok: vygl.php.codeigniter.view-unescaped-xss
        echo "<h1>Welcome</h1>";
    }
}
