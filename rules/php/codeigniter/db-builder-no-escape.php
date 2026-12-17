<?php

class OrderModel extends CI_Model
{
    public function filter()
    {
        $cond = $this->input->get('cond');

        // ruleid: vygl.php.codeigniter.db-builder-no-escape
        $this->db->where($cond, null, FALSE);

        return $this->db->get('orders')->result();
    }

    public function byStatus()
    {
        $status = $this->input->post('status');

        // ruleid: vygl.php.codeigniter.db-builder-no-escape
        $this->db->or_where("status", $status, false);
    }

    public function sort()
    {
        $col = $this->request->getGet('sort');

        // ruleid: vygl.php.codeigniter.db-builder-no-escape
        $this->db->order_by($col, 'ASC', FALSE);
    }

    public function safeEscaped()
    {
        $name = $this->input->post('name');

        // ok: vygl.php.codeigniter.db-builder-no-escape
        $this->db->where('name', $name);

        return $this->db->get('orders')->result();
    }

    public function safeLike()
    {
        $term = $this->input->get('q');

        // ok: vygl.php.codeigniter.db-builder-no-escape
        $this->db->like('name', $term);
    }
}
