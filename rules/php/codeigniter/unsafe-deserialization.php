<?php

class CartController extends CI_Controller
{
    public function restore()
    {
        $data = $this->input->cookie('cart');

        // ruleid: vygl.php.codeigniter.unsafe-deserialization
        $cart = unserialize($data);
    }

    public function load()
    {
        $state = $this->input->post('state');

        // ruleid: vygl.php.codeigniter.unsafe-deserialization
        $obj = unserialize($state);
    }

    public function ci4()
    {
        $blob = $this->request->getGet('blob');

        // ruleid: vygl.php.codeigniter.unsafe-deserialization
        return unserialize($blob);
    }

    public function safeJson()
    {
        $data = $this->input->cookie('cart');

        // ok: vygl.php.codeigniter.unsafe-deserialization
        $cart = json_decode($data, true);
    }

    public function safeNoClasses()
    {
        $data = $this->input->post('state');

        // ok: vygl.php.codeigniter.unsafe-deserialization
        $obj = unserialize($data, ['allowed_classes' => false]);
    }
}
