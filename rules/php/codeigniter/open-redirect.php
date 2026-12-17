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
