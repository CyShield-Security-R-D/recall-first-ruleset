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

    // A registry / container / cache accessor is not request data.
    public function ci4NonRequestReceiver()
    {
        $name = $this->registry->getGet('view');

        // ok: vygl.php.codeigniter.view-path-injection
        return view($name);
    }

    // A request object held in a local under another name is still request data.
    public function ci4RequestHeldInLocal()
    {
        $held = $this->requestStack->getCurrentRequest();

        $name = $held->getGet('view');

        // ruleid: vygl.php.codeigniter.view-path-injection
        return view($name);
    }

    // So is the request resolved from the container by its service name.
    public function ci4RequestFromContainer()
    {
        $name = app('request')->getGet('view');

        // ruleid: vygl.php.codeigniter.view-path-injection
        return view($name);
    }

    // A local assigned from something that is not a request stays untracked.
    public function ci4RegistryHeldInLocal()
    {
        $held = $this->registry;

        $name = $held->getGet('view');

        // ok: vygl.php.codeigniter.view-path-injection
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

    // Set by the web server, not by the client.
    public function getSourceServerSetKey()
    {
        // ok: vygl.php.codeigniter.view-path-injection
        return view($_SERVER['DOCUMENT_ROOT']);
    }

    // A request header is client input.
    public function getSourceClientHeaderKey()
    {
        // ruleid: vygl.php.codeigniter.view-path-injection
        return view($_SERVER['HTTP_X_ORIGINAL_URL']);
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

function codeigniter_view_path_injection_realpath_containment(string $base): void
{
    $real = realpath($base . '/' . $_GET['file']);
    if ($real === false || strpos($real, $base . DIRECTORY_SEPARATOR) !== 0) {
        http_response_code(403);
        exit;
    }
    // ok: vygl.php.codeigniter.view-path-injection
    readfile($real);
}

function codeigniter_view_path_injection_realpath_containment_starts_with(string $base): void
{
    $real = realpath($base . '/' . $_GET['file']);
    if (!str_starts_with($real, $base . DIRECTORY_SEPARATOR)) {
        throw new RuntimeException('outside base');
    }
    // ok: vygl.php.codeigniter.view-path-injection
    readfile($real);
}

function codeigniter_view_path_injection_prefix_test_without_realpath(string $base): void
{
    // a prefix test on the raw string does not stop /base/../../etc/passwd
    $path = $base . '/' . $_GET['file'];
    if (strpos($path, $base) !== 0) {
        exit;
    }
    // ruleid: vygl.php.codeigniter.view-path-injection
    readfile($path);
}

function codeigniter_view_path_injection_realpath_without_exit(string $base): void
{
    $real = realpath($base . '/' . $_GET['file']);
    if (strpos($real, $base) !== 0) {
        error_log('outside base');
    }
    // ruleid: vygl.php.codeigniter.view-path-injection
    readfile($real);
}

function codeigniter_view_path_injection_upload_tmp_name(): void
{
    // the server-generated temporary path is not attacker-controlled
    // ok: vygl.php.codeigniter.view-path-injection
    copy($_FILES['doc']['tmp_name'], '/var/app/uploads/fixed.bin');

    $upload = $_FILES['doc'];
    // ok: vygl.php.codeigniter.view-path-injection
    copy($upload['tmp_name'], '/var/app/uploads/fixed.bin');

    // the client-supplied file name is
    // ruleid: vygl.php.codeigniter.view-path-injection
    copy($_FILES['doc']['tmp_name'], '/var/app/uploads/' . $_FILES['doc']['name']);
}

function codeigniter_view_path_injection_tainted_content_fixed_path(): void
{
    // tainted content written to a fixed path is not path traversal
    // ok: vygl.php.codeigniter.view-path-injection
    file_put_contents('reports/latest.txt', $_POST['body']);

    // ruleid: vygl.php.codeigniter.view-path-injection
    file_put_contents('reports/' . $_POST['name'], 'x');
}

function codeigniter_view_path_injection_realpath_containment_inside_and(string $base, bool $isAdmin): void
{
    // the exit is skipped when the other operand is false: not a containment guard
    $real = realpath($base . '/' . $_GET['file']);
    if (strpos($real, $base . DIRECTORY_SEPARATOR) !== 0 && !$isAdmin) {
        exit;
    }
    // ruleid: vygl.php.codeigniter.view-path-injection
    readfile($real);
}

function codeigniter_view_path_injection_realpath_containment_negated(string $base): void
{
    // inverted test: the exit runs for paths INSIDE the base
    $real = realpath($base . '/' . $_GET['file']);
    if (!(strpos($real, $base . DIRECTORY_SEPARATOR) !== 0)) {
        exit;
    }
    // ruleid: vygl.php.codeigniter.view-path-injection
    readfile($real);
}

function codeigniter_view_path_injection_realpath_containment_or_arm(string $base): void
{
    $real = realpath($base . '/' . $_GET['file']);
    if (!$real || strncmp($real, $base . DIRECTORY_SEPARATOR, strlen($base) + 1) !== 0) {
        return;
    }
    // ok: vygl.php.codeigniter.view-path-injection
    readfile($real);
}

function codeigniter_view_path_injection_tmp_name_key_outside_files(): void
{
    // a 'tmp_name' key read from $_POST is ordinary client input, not PHP's upload path
    // ruleid: vygl.php.codeigniter.view-path-injection
    copy($_POST['doc']['tmp_name'], '/var/app/uploads/fixed.bin');

    foreach ($_FILES as $upload) {
        // ok: vygl.php.codeigniter.view-path-injection
        copy($upload['tmp_name'], '/var/app/uploads/fixed.bin');
    }
}
