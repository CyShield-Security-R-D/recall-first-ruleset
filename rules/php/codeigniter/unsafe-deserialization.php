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

    // A registry / container / cache accessor is not request data.
    public function ci4NonRequestReceiver()
    {
        $blob = $this->registry->getGet('blob');

        // ok: vygl.php.codeigniter.unsafe-deserialization
        return unserialize($blob);
    }

    // A request object held in a local under another name is still request data.
    public function ci4RequestHeldInLocal()
    {
        $held = $this->requestStack->getCurrentRequest();

        $blob = $held->getGet('blob');

        // ruleid: vygl.php.codeigniter.unsafe-deserialization
        return unserialize($blob);
    }

    // So is the request resolved from the container by its service name.
    public function ci4RequestFromContainer()
    {
        $blob = app('request')->getGet('blob');

        // ruleid: vygl.php.codeigniter.unsafe-deserialization
        return unserialize($blob);
    }

    // A local assigned from something that is not a request stays untracked.
    public function ci4RegistryHeldInLocal()
    {
        $held = $this->registry;

        $blob = $held->getGet('blob');

        // ok: vygl.php.codeigniter.unsafe-deserialization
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
