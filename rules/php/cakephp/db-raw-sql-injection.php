<?php

use Cake\Database\Connection;
use Cake\ORM\Query;

class ArticlesController extends AppController
{
    public function search(): void
    {
        $name = $this->request->getQuery('name');

        // ruleid: vygl.php.cakephp.db-raw-sql-injection
        $this->Articles->find()->where("name = '" . $name . "'")->toArray();
    }

    public function findById(Connection $conn): void
    {
        $id = $_GET['id'];

        // ruleid: vygl.php.cakephp.db-raw-sql-injection
        $conn->execute("SELECT * FROM users WHERE id = " . $id);
    }

    public function rawQuery(Connection $conn): void
    {
        $status = $_POST['status'];

        // ruleid: vygl.php.cakephp.db-raw-sql-injection
        $conn->query("SELECT * FROM orders WHERE status = '" . $status . "'");
    }

    public function andWhereRaw(Query $q): void
    {
        $role = $_REQUEST['role'];

        // ruleid: vygl.php.cakephp.db-raw-sql-injection
        $q->andWhere("role = '" . $role . "'")->toArray();
    }

    public function safeParams(Connection $conn): void
    {
        $id = $_GET['id'];

        // ok: vygl.php.cakephp.db-raw-sql-injection
        $conn->execute("SELECT * FROM users WHERE id = ?", [$id]);
    }

    public function safeOrm(): void
    {
        $name = $this->request->getQuery('name');

        // ok: vygl.php.cakephp.db-raw-sql-injection
        $this->Articles->find()->where(['name' => $name])->toArray();
    }

    public function safeStatic(Connection $conn): void
    {
        // ok: vygl.php.cakephp.db-raw-sql-injection
        $conn->execute("SELECT COUNT(*) FROM users");
    }
}
