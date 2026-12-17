<?php

class UserModel extends CI_Model
{
    public function find()
    {
        $id = $this->input->get('id');

        // ruleid: vygl.php.codeigniter.db-query-sql-injection
        return $this->db->query("SELECT * FROM users WHERE id = " . $id);
    }

    // Set by the web server, not by the client.
    public function findServerSetKey()
    {
        $id = $_SERVER['DOCUMENT_ROOT'];

        // ok: vygl.php.codeigniter.db-query-sql-injection
        return $this->db->query("SELECT * FROM users WHERE id = " . $id);
    }

    // A request header is client input.
    public function findClientHeaderKey()
    {
        $id = $_SERVER['HTTP_X_ORIGINAL_URL'];

        // ruleid: vygl.php.codeigniter.db-query-sql-injection
        return $this->db->query("SELECT * FROM users WHERE id = " . $id);
    }

    public function search()
    {
        $name = $this->input->post('name');
        $db = $this->db;

        // ruleid: vygl.php.codeigniter.db-query-sql-injection
        $db->query("SELECT * FROM users WHERE name = '$name'");
    }

    public function ci4()
    {
        $term = $this->request->getGet('q');

        // ruleid: vygl.php.codeigniter.db-query-sql-injection
        return $this->db->simple_query("SELECT * FROM posts WHERE title LIKE '%" . $term . "%'");
    }

    // A registry / container / cache accessor is not request data.
    public function ci4NonRequestReceiver()
    {
        $term = $this->registry->getGet('q');

        // ok: vygl.php.codeigniter.db-query-sql-injection
        return $this->db->simple_query("SELECT * FROM posts WHERE title LIKE '%" . $term . "%'");
    }

    // A request object held in a local under another name is still request data.
    public function ci4RequestHeldInLocal()
    {
        $held = $this->requestStack->getCurrentRequest();

        $term = $held->getGet('q');

        // ruleid: vygl.php.codeigniter.db-query-sql-injection
        return $this->db->simple_query("SELECT * FROM posts WHERE title LIKE '%" . $term . "%'");
    }

    // So is the request resolved from the container by its service name.
    public function ci4RequestFromContainer()
    {
        $term = app('request')->getGet('q');

        // ruleid: vygl.php.codeigniter.db-query-sql-injection
        return $this->db->simple_query("SELECT * FROM posts WHERE title LIKE '%" . $term . "%'");
    }

    // A local assigned from something that is not a request stays untracked.
    public function ci4RegistryHeldInLocal()
    {
        $held = $this->registry;

        $term = $held->getGet('q');

        // ok: vygl.php.codeigniter.db-query-sql-injection
        return $this->db->simple_query("SELECT * FROM posts WHERE title LIKE '%" . $term . "%'");
    }

    public function safeBinding()
    {
        $id = $this->input->get('id');

        // ok: vygl.php.codeigniter.db-query-sql-injection
        return $this->db->query("SELECT * FROM users WHERE id = ?", [$id]);
    }

    public function safeEscape()
    {
        $name = $this->input->post('name');
        $safe = $this->db->escape($name);

        // ok: vygl.php.codeigniter.db-query-sql-injection
        return $this->db->query("SELECT * FROM users WHERE name = " . $safe);
    }

    public function safeStatic()
    {
        // ok: vygl.php.codeigniter.db-query-sql-injection
        return $this->db->query("SELECT * FROM users WHERE active = 1");
    }
}
