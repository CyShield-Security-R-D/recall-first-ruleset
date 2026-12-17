<?php

class UploadController extends CI_Controller
{
    public function avatar()
    {
        $config = [];
        $config['upload_path'] = './uploads/';
        // ruleid: vygl.php.codeigniter.upload-unrestricted-types
        $config['allowed_types'] = '*';

        $this->load->library('upload', $config);
        $this->upload->do_upload('userfile');
    }

    public function doc()
    {
        // ruleid: vygl.php.codeigniter.upload-unrestricted-types
        $config = ['upload_path' => './docs/', 'allowed_types' => '*'];

        $this->load->library('upload', $config);
    }

    public function safeTypes()
    {
        $config = [];
        $config['upload_path'] = './uploads/';
        // ok: vygl.php.codeigniter.upload-unrestricted-types
        $config['allowed_types'] = 'gif|jpg|png';

        $this->load->library('upload', $config);
    }
}
