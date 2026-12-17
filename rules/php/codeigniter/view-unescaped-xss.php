<?php

class PageController extends CI_Controller
{
    public function hello()
    {
        $name = $this->input->get('name');

        // ruleid: vygl.php.codeigniter.view-unescaped-xss
        echo "<h1>Hello " . $name . "</h1>";
    }

    // Set by the web server, not by the client.
    public function helloServerSetKey()
    {
        $name = $_SERVER['DOCUMENT_ROOT'];

        // ok: vygl.php.codeigniter.view-unescaped-xss
        echo "<h1>Hello " . $name . "</h1>";
    }

    // A request header is client input.
    public function helloClientHeaderKey()
    {
        $name = $_SERVER['HTTP_X_ORIGINAL_URL'];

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

    // A registry / container / cache accessor is not request data.
    public function ci4NonRequestReceiver()
    {
        $q = $this->registry->getGet('q');

        // ok: vygl.php.codeigniter.view-unescaped-xss
        $this->response->setBody("Results for: " . $q);
    }

    // A request object held in a local under another name is still request data.
    public function ci4RequestHeldInLocal()
    {
        $held = $this->requestStack->getCurrentRequest();

        $q = $held->getGet('q');

        // ruleid: vygl.php.codeigniter.view-unescaped-xss
        $this->response->setBody("Results for: " . $q);
    }

    // So is the request resolved from the container by its service name.
    public function ci4RequestFromContainer()
    {
        $q = app('request')->getGet('q');

        // ruleid: vygl.php.codeigniter.view-unescaped-xss
        $this->response->setBody("Results for: " . $q);
    }

    // A local assigned from something that is not a request stays untracked.
    public function ci4RegistryHeldInLocal()
    {
        $held = $this->registry;

        $q = $held->getGet('q');

        // ok: vygl.php.codeigniter.view-unescaped-xss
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
