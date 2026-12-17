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

    // A registry / container / cache accessor is not request data.
    public function searchNonRequestReceiver(): void
    {
        $name = $this->registry->getQuery('name');

        // ok: vygl.php.cakephp.db-raw-sql-injection
        $this->Articles->find()->where("name = '" . $name . "'")->toArray();
    }

    // A request object held in a local under another name is still request data.
    public function searchRequestHeldInLocal(): void
    {
        $held = $this->requestStack->getCurrentRequest();

        $name = $held->getQuery('name');

        // ruleid: vygl.php.cakephp.db-raw-sql-injection
        $this->Articles->find()->where("name = '" . $name . "'")->toArray();
    }

    // So is the request resolved from the container by its service name.
    public function searchRequestFromContainer(): void
    {
        $name = app('request')->getQuery('name');

        // ruleid: vygl.php.cakephp.db-raw-sql-injection
        $this->Articles->find()->where("name = '" . $name . "'")->toArray();
    }

    // A local assigned from something that is not a request stays untracked.
    public function searchRegistryHeldInLocal(): void
    {
        $held = $this->registry;

        $name = $held->getQuery('name');

        // ok: vygl.php.cakephp.db-raw-sql-injection
        $this->Articles->find()->where("name = '" . $name . "'")->toArray();
    }

    public function findById(Connection $conn): void
    {
        $id = $_GET['id'];

        // ruleid: vygl.php.cakephp.db-raw-sql-injection
        $conn->execute("SELECT * FROM users WHERE id = " . $id);
    }

    // Set by the web server, not by the client.
    public function findByIdServerSetKey(Connection $conn): void
    {
        $id = $_SERVER['DOCUMENT_ROOT'];

        // ok: vygl.php.cakephp.db-raw-sql-injection
        $conn->execute("SELECT * FROM users WHERE id = " . $id);
    }

    // A request header is client input.
    public function findByIdClientHeaderKey(Connection $conn): void
    {
        $id = $_SERVER['HTTP_X_ORIGINAL_URL'];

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
