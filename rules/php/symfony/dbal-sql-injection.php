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
