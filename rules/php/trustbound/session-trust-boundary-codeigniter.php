<?php

// ========================================================================
// CWE-501 Trust Boundary Violation — CodeIgniter session sinks
// ========================================================================

// ============== CodeIgniter 3 ==============
class CI3_SessionController extends CI_Controller
{
    // ---- CI3: set_userdata from input->get ----
    public function store_role()
    {
        // ruleid: vygl.php.trustbound.session-trust-boundary-codeigniter
        $this->session->set_userdata('role', $this->input->get('role'));
    }

    // ---- CI3: set_userdata from input->post ----
    public function store_user()
    {
        $username = $this->input->post('username');
        // ruleid: vygl.php.trustbound.session-trust-boundary-codeigniter
        $this->session->set_userdata('username', $username);
    }

    // ---- CI3: set_flashdata from post ----
    public function flash_notice()
    {
        // ruleid: vygl.php.trustbound.session-trust-boundary-codeigniter
        $this->session->set_flashdata('notice', $this->input->post('msg'));
    }

    // ---- CI3: set_tempdata from get ----
    public function temp_pref()
    {
        // ruleid: vygl.php.trustbound.session-trust-boundary-codeigniter
        $this->session->set_tempdata('pref', $this->input->get('pref'), 300);
    }

    // ---- ok: intval cast ----
    public function safe_store()
    {
        // ok: vygl.php.trustbound.session-trust-boundary-codeigniter
        $this->session->set_userdata('page', intval($this->input->get('page')));
    }
}

// ============== CodeIgniter 4 ==============
class CI4_SessionController extends \CodeIgniter\Controller
{
    // ---- CI4: session->set from request ----
    public function store_perm()
    {
        $session = \Config\Services::session();
        // ruleid: vygl.php.trustbound.session-trust-boundary-codeigniter
        $session->set('is_admin', $this->request->getGet('is_admin'));
    }

    // ---- CI4: session->setFlashdata ----
    public function flash_raw()
    {
        $session = \Config\Services::session();
        // ruleid: vygl.php.trustbound.session-trust-boundary-codeigniter
        $session->setFlashdata('error', $this->request->getPost('error'));
    }

    // ---- ok: (int) cast ----
    public function safe_page()
    {
        $session = \Config\Services::session();
        // ok: vygl.php.trustbound.session-trust-boundary-codeigniter
        $session->set('page', (int)$this->request->getGet('page'));
    }
}
