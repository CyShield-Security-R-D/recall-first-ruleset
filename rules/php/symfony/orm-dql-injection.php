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
