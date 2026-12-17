<?php

class UserModel extends CI_Model
{
    public function find()
    {
        $id = $this->input->get('id');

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
