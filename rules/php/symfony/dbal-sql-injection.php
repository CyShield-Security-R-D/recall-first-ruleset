<?php

namespace App\Controller;

use Doctrine\DBAL\Connection;
use Symfony\Component\HttpFoundation\Request;
use Symfony\Component\HttpFoundation\JsonResponse;
use Symfony\Bundle\FrameworkBundle\Controller\AbstractController;

class UserLookupController extends AbstractController
{
    public function search(Request $request, Connection $conn): JsonResponse
    {
        $name = $request->query->get('name');

        // ruleid: vygl.php.symfony.dbal-sql-injection
        $rows = $conn->fetchAllAssociative("SELECT * FROM users WHERE name = '" . $name . "'");

        return new JsonResponse($rows);
    }

    // Set by the web server, not by the client.
    public function searchServerSetKey(Request $request, Connection $conn): JsonResponse
    {
        $name = $_SERVER['DOCUMENT_ROOT'];

        // ok: vygl.php.symfony.dbal-sql-injection
        $rows = $conn->fetchAllAssociative("SELECT * FROM users WHERE name = '" . $name . "'");

        return new JsonResponse($rows);
    }

    // A request header is client input.
    public function searchClientHeaderKey(Request $request, Connection $conn): JsonResponse
    {
        $name = $_SERVER['HTTP_X_ORIGINAL_URL'];

        // ruleid: vygl.php.symfony.dbal-sql-injection
        $rows = $conn->fetchAllAssociative("SELECT * FROM users WHERE name = '" . $name . "'");

        return new JsonResponse($rows);
    }

    // A parameter declared with a request type is request data under any name.
    public function searchTypedOtherName(Request $incoming, Connection $conn): JsonResponse
    {
        $name = $incoming->query->get('name');

        // ruleid: vygl.php.symfony.dbal-sql-injection
        $rows = $conn->fetchAllAssociative("SELECT * FROM users WHERE name = '" . $name . "'");

        return new JsonResponse($rows);
    }

    // A registry / container / cache accessor is not request data.
    public function searchNonRequestReceiver(Request $request, Connection $conn): JsonResponse
    {
        $name = $this->registry->query->get('name');

        // ok: vygl.php.symfony.dbal-sql-injection
        $rows = $conn->fetchAllAssociative("SELECT * FROM users WHERE name = '" . $name . "'");

        return new JsonResponse($rows);
    }

    // A request object held in a local under another name is still request data.
    public function searchRequestHeldInLocal(Request $request, Connection $conn): JsonResponse
    {
        $held = $this->requestStack->getCurrentRequest();

        $name = $held->query->get('name');

        // ruleid: vygl.php.symfony.dbal-sql-injection
        $rows = $conn->fetchAllAssociative("SELECT * FROM users WHERE name = '" . $name . "'");

        return new JsonResponse($rows);
    }

    // So is the request resolved from the container by its service name.
    public function searchRequestFromContainer(Request $request, Connection $conn): JsonResponse
    {
        $name = app('request')->query->get('name');

        // ruleid: vygl.php.symfony.dbal-sql-injection
        $rows = $conn->fetchAllAssociative("SELECT * FROM users WHERE name = '" . $name . "'");

        return new JsonResponse($rows);
    }

    // A local assigned from something that is not a request stays untracked.
    public function searchRegistryHeldInLocal(Request $request, Connection $conn): JsonResponse
    {
        $held = $this->registry;

        $name = $held->query->get('name');

        // ok: vygl.php.symfony.dbal-sql-injection
        $rows = $conn->fetchAllAssociative("SELECT * FROM users WHERE name = '" . $name . "'");

        return new JsonResponse($rows);
    }

    public function byId(Request $request, Connection $conn): JsonResponse
    {
        $id = $request->request->get('id');

        // ruleid: vygl.php.symfony.dbal-sql-injection
        $row = $conn->executeQuery("SELECT * FROM users WHERE id = " . $id)->fetchAssociative();

        return new JsonResponse($row);
    }

    public function execQuery(Request $request, Connection $conn): JsonResponse
    {
        $status = $request->request->get('status');

        // ruleid: vygl.php.symfony.dbal-sql-injection
        $conn->exec("UPDATE orders SET status = '" . $status . "'");

        return new JsonResponse(['ok' => true]);
    }

    public function prepareQuery(Request $request, Connection $conn): JsonResponse
    {
        $col = $request->headers->get('X-Sort');

        // ruleid: vygl.php.symfony.dbal-sql-injection
        $stmt = $conn->prepare("SELECT * FROM users ORDER BY " . $col);

        // ruleid: vygl.php.symfony.dbal-sql-injection
        return new JsonResponse($stmt->fetchAllAssociative());
    }

    public function fetchNumericQuery(Request $request, Connection $conn): JsonResponse
    {
        $type = $request->cookies->get('type');

        // ruleid: vygl.php.symfony.dbal-sql-injection
        $row = $conn->fetchNumeric("SELECT id, name FROM products WHERE type = '" . $type . "'");

        return new JsonResponse($row);
    }

    public function safe(Request $request, Connection $conn): JsonResponse
    {
        // ok: vygl.php.symfony.dbal-sql-injection
        $row = $conn->executeQuery('SELECT * FROM users WHERE active = 1')->fetchAssociative();

        return new JsonResponse($row);
    }
}
