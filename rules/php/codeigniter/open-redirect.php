<?php

class AuthController extends CI_Controller
{
    public function login()
    {
        $next = $this->input->get('next');

        // ruleid: vygl.php.codeigniter.open-redirect
        redirect($next);
    }

    public function logout()
    {
        $url = $this->input->post('return_to');

        // ruleid: vygl.php.codeigniter.open-redirect
        $this->response->redirect($url);
    }

    public function ci4()
    {
        $dest = $this->request->getGet('to');

        // ruleid: vygl.php.codeigniter.open-redirect
        header("Location: " . $dest);
    }

    // A registry / container / cache accessor is not request data.
    public function ci4NonRequestReceiver()
    {
        $dest = $this->registry->getGet('to');

        // ok: vygl.php.codeigniter.open-redirect
        header("Location: " . $dest);
    }

    // A request object held in a local under another name is still request data.
    public function ci4RequestHeldInLocal()
    {
        $held = $this->requestStack->getCurrentRequest();

        $dest = $held->getGet('to');

        // ruleid: vygl.php.codeigniter.open-redirect
        header("Location: " . $dest);
    }

    // So is the request resolved from the container by its service name.
    public function ci4RequestFromContainer()
    {
        $dest = app('request')->getGet('to');

        // ruleid: vygl.php.codeigniter.open-redirect
        header("Location: " . $dest);
    }

    // A local assigned from something that is not a request stays untracked.
    public function ci4RegistryHeldInLocal()
    {
        $held = $this->registry;

        $dest = $held->getGet('to');

        // ok: vygl.php.codeigniter.open-redirect
        header("Location: " . $dest);
    }

    public function safeStatic()
    {
        // ok: vygl.php.codeigniter.open-redirect
        redirect('dashboard');
    }

    public function safeAllowlist()
    {
        $allowed = ['home' => '/home', 'profile' => '/profile'];
        $dest = $allowed[$this->input->get('next')] ?? '/home';

        // ok: vygl.php.codeigniter.open-redirect
        redirect($dest);
    }
}
