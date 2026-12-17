<?php

namespace App\Controller;

use Doctrine\ORM\EntityManagerInterface;
use Symfony\Component\HttpFoundation\Request;
use Symfony\Component\HttpFoundation\JsonResponse;
use Symfony\Bundle\FrameworkBundle\Controller\AbstractController;

class ArticleController extends AbstractController
{
    public function listByStatus(Request $request, EntityManagerInterface $em): JsonResponse
    {
        $status = $request->query->get('status');

        // ruleid: vygl.php.symfony.orm-dql-injection
        $query = $em->createQuery("SELECT a FROM App\\Entity\\Article a WHERE a.status = '" . $status . "'");

        return new JsonResponse($query->getResult());
    }

    // Set by the web server, not by the client.
    public function listByStatusServerSetKey(Request $request, EntityManagerInterface $em): JsonResponse
    {
        $status = $_SERVER['DOCUMENT_ROOT'];

        // ok: vygl.php.symfony.orm-dql-injection
        $query = $em->createQuery("SELECT a FROM App\\Entity\\Article a WHERE a.status = '" . $status . "'");

        return new JsonResponse($query->getResult());
    }

    // A request header is client input.
    public function listByStatusClientHeaderKey(Request $request, EntityManagerInterface $em): JsonResponse
    {
        $status = $_SERVER['HTTP_X_ORIGINAL_URL'];

        // ruleid: vygl.php.symfony.orm-dql-injection
        $query = $em->createQuery("SELECT a FROM App\\Entity\\Article a WHERE a.status = '" . $status . "'");

        return new JsonResponse($query->getResult());
    }

    // A parameter declared with a request type is request data under any name.
    public function listByStatusTypedOtherName(Request $incoming, EntityManagerInterface $em): JsonResponse
    {
        $status = $incoming->query->get('status');

        // ruleid: vygl.php.symfony.orm-dql-injection
        $query = $em->createQuery("SELECT a FROM App\\Entity\\Article a WHERE a.status = '" . $status . "'");

        return new JsonResponse($query->getResult());
    }

    // A registry / container / cache accessor is not request data.
    public function listByStatusNonRequestReceiver(Request $request, EntityManagerInterface $em): JsonResponse
    {
        $status = $this->registry->query->get('status');

        // ok: vygl.php.symfony.orm-dql-injection
        $query = $em->createQuery("SELECT a FROM App\\Entity\\Article a WHERE a.status = '" . $status . "'");

        return new JsonResponse($query->getResult());
    }

    // A request object held in a local under another name is still request data.
    public function listByStatusRequestHeldInLocal(Request $request, EntityManagerInterface $em): JsonResponse
    {
        $held = $this->requestStack->getCurrentRequest();

        $status = $held->query->get('status');

        // ruleid: vygl.php.symfony.orm-dql-injection
        $query = $em->createQuery("SELECT a FROM App\\Entity\\Article a WHERE a.status = '" . $status . "'");

        return new JsonResponse($query->getResult());
    }

    // So is the request resolved from the container by its service name.
    public function listByStatusRequestFromContainer(Request $request, EntityManagerInterface $em): JsonResponse
    {
        $status = app('request')->query->get('status');

        // ruleid: vygl.php.symfony.orm-dql-injection
        $query = $em->createQuery("SELECT a FROM App\\Entity\\Article a WHERE a.status = '" . $status . "'");

        return new JsonResponse($query->getResult());
    }

    // A local assigned from something that is not a request stays untracked.
    public function listByStatusRegistryHeldInLocal(Request $request, EntityManagerInterface $em): JsonResponse
    {
        $held = $this->registry;

        $status = $held->query->get('status');

        // ok: vygl.php.symfony.orm-dql-injection
        $query = $em->createQuery("SELECT a FROM App\\Entity\\Article a WHERE a.status = '" . $status . "'");

        return new JsonResponse($query->getResult());
    }

    public function filter(Request $request, EntityManagerInterface $em): JsonResponse
    {
        $author = $request->query->get('author');
        $qb = $em->getRepository('App\\Entity\\Article')->createQueryBuilder('a');

        // ruleid: vygl.php.symfony.orm-dql-injection
        $qb->andWhere("a.author = '" . $author . "'");

        return new JsonResponse($qb->getQuery()->getResult());
    }

    public function nativeQuery(Request $request, EntityManagerInterface $em): JsonResponse
    {
        $type = $request->cookies->get('type');
        $rsm = new \Doctrine\ORM\Query\ResultSetMapping();

        // ruleid: vygl.php.symfony.orm-dql-injection
        $query = $em->createNativeQuery("SELECT * FROM articles WHERE type = '" . $type . "'", $rsm);

        return new JsonResponse($query->getResult());
    }

    public function orderByTainted(Request $request, EntityManagerInterface $em): JsonResponse
    {
        $sort = $request->headers->get('X-Sort-Col');
        $qb = $em->createQueryBuilder();
        $qb->select('u')->from('App\\Entity\\User', 'u');

        // ruleid: vygl.php.symfony.orm-dql-injection
        $qb->orderBy($sort);

        return new JsonResponse($qb->getQuery()->getResult());
    }

    public function safe(Request $request, EntityManagerInterface $em): JsonResponse
    {
        $status = $request->query->get('status');
        $qb = $em->getRepository('App\\Entity\\Article')->createQueryBuilder('a');

        // ok: vygl.php.symfony.orm-dql-injection
        $qb->andWhere('a.status = :status')->setParameter('status', $status);

        return new JsonResponse($qb->getQuery()->getResult());
    }
}
