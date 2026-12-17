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

    // Set by the web server, not by the client.
    public function store_roleServerSetKey()
    {
        // ok: vygl.php.trustbound.session-trust-boundary-codeigniter
        $this->session->set_userdata('role', $_SERVER['DOCUMENT_ROOT']);
    }

    // A request header is client input.
    public function store_roleClientHeaderKey()
    {
        // ruleid: vygl.php.trustbound.session-trust-boundary-codeigniter
        $this->session->set_userdata('role', $_SERVER['HTTP_X_ORIGINAL_URL']);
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

function trustbound_session_trust_boundary_codeigniter_non_session_receiver($response, $cache): void
{
    // a response header bag / cache / registry is not the session store
    // ok: vygl.php.trustbound.session-trust-boundary-codeigniter
    $response->headers->set('X-Role', $_GET['role']);

    // ok: vygl.php.trustbound.session-trust-boundary-codeigniter
    $cache->set('role', $_GET['role']);
}

function trustbound_session_trust_boundary_codeigniter_session_receiver($session, $ctx): void
{
    // ruleid: vygl.php.trustbound.session-trust-boundary-codeigniter
    $session->set('role', $_GET['role']);

    // ruleid: vygl.php.trustbound.session-trust-boundary-codeigniter
    $ctx->userSession->set('role', $_GET['role']);
}

function trustbound_session_trust_boundary_codeigniter_session_held_in_local($request, $registry): void
{
    // the session held in a local under another name is still the session store
    $store = $request->getSession();
    // ruleid: vygl.php.trustbound.session-trust-boundary-codeigniter
    $store->set('role', $_GET['role']);

    // so is the session resolved from the container by its service name
    // ruleid: vygl.php.trustbound.session-trust-boundary-codeigniter
    app('session')->set('role', $_GET['role']);

    // a local assigned from something that is not a session stays unreported
    $bag = $registry->lookup('prefs');
    // ok: vygl.php.trustbound.session-trust-boundary-codeigniter
    $bag->set('role', $_GET['role']);
}
