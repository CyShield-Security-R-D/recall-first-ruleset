<?php

namespace App\Controller;

use Symfony\Component\Ldap\Ldap;
use Symfony\Component\HttpFoundation\Request;
use Symfony\Component\HttpFoundation\JsonResponse;
use Symfony\Bundle\FrameworkBundle\Controller\AbstractController;

class DirectoryController extends AbstractController
{
    public function find(Request $request, Ldap $ldap): JsonResponse
    {
        $user = $request->query->get('username');

        // ruleid: vygl.php.symfony.ldap-injection
        $results = $ldap->query('dc=example,dc=com', '(uid=' . $user . ')')->execute();

        return new JsonResponse(count($results));
    }

    public function search(Request $request, $conn): JsonResponse
    {
        $cn = $request->request->get('cn');

        // ruleid: vygl.php.symfony.ldap-injection
        $sr = ldap_search($conn, 'dc=example,dc=com', '(cn=' . $cn . ')');

        return new JsonResponse('done');
    }

    public function safe(Request $request, Ldap $ldap): JsonResponse
    {
        $user = ldap_escape($request->query->get('username'), '', LDAP_ESCAPE_FILTER);

        // ok: vygl.php.symfony.ldap-injection
        $results = $ldap->query('dc=example,dc=com', '(uid=' . $user . ')')->execute();

        return new JsonResponse(count($results));
    }
}
