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

    // A parameter declared with a request type is request data under any name.
    public function findTypedOtherName(Request $incoming, Ldap $ldap): JsonResponse
    {
        $user = $incoming->query->get('username');

        // ruleid: vygl.php.symfony.ldap-injection
        $results = $ldap->query('dc=example,dc=com', '(uid=' . $user . ')')->execute();

        return new JsonResponse(count($results));
    }

    // A registry / container / cache accessor is not request data.
    public function findNonRequestReceiver(Request $request, Ldap $ldap): JsonResponse
    {
        $user = $this->registry->query->get('username');

        // ok: vygl.php.symfony.ldap-injection
        $results = $ldap->query('dc=example,dc=com', '(uid=' . $user . ')')->execute();

        return new JsonResponse(count($results));
    }

    // A request object held in a local under another name is still request data.
    public function findRequestHeldInLocal(Request $request, Ldap $ldap): JsonResponse
    {
        $held = $this->requestStack->getCurrentRequest();

        $user = $held->query->get('username');

        // ruleid: vygl.php.symfony.ldap-injection
        $results = $ldap->query('dc=example,dc=com', '(uid=' . $user . ')')->execute();

        return new JsonResponse(count($results));
    }

    // So is the request resolved from the container by its service name.
    public function findRequestFromContainer(Request $request, Ldap $ldap): JsonResponse
    {
        $user = app('request')->query->get('username');

        // ruleid: vygl.php.symfony.ldap-injection
        $results = $ldap->query('dc=example,dc=com', '(uid=' . $user . ')')->execute();

        return new JsonResponse(count($results));
    }

    // A local assigned from something that is not a request stays untracked.
    public function findRegistryHeldInLocal(Request $request, Ldap $ldap): JsonResponse
    {
        $held = $this->registry;

        $user = $held->query->get('username');

        // ok: vygl.php.symfony.ldap-injection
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
