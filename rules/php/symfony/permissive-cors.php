<?php

namespace App\Controller;

use Symfony\Bundle\FrameworkBundle\Controller\AbstractController;
use Symfony\Component\HttpFoundation\JsonResponse;
use Symfony\Component\HttpFoundation\Response;

class ForecastController extends AbstractController
{
    public function today(): Response
    {
        // ruleid: vygl.php.symfony.permissive-cors
        return new Response($this->forecastJson(), 200, ['Content-Type' => 'application/json', 'Access-Control-Allow-Origin' => '*']);
    }

    public function week(): JsonResponse
    {
        // ruleid: vygl.php.symfony.permissive-cors
        return new JsonResponse($this->weekData(), 200, array('Access-Control-Allow-Origin' => '*'));
    }

    public function alerts(): Response
    {
        $reply = new Response($this->alertsJson());
        // ruleid: vygl.php.symfony.permissive-cors
        $reply->headers->set('Access-Control-Allow-Origin', '*');
        return $reply;
    }

    public function radar(): Response
    {
        // ruleid: vygl.php.symfony.permissive-cors
        $extra = ['Cache-Control' => 'max-age=60', 'Access-Control-Allow-Origin' => '*'];
        return new Response($this->radarPng(), 200, $extra);
    }

    public function partnerFeed(): Response
    {
        // ok: vygl.php.symfony.permissive-cors
        return new Response($this->forecastJson(), 200, ['Access-Control-Allow-Origin' => 'https://partner.weather.example']);
    }

    public function stations(): Response
    {
        $reply = new JsonResponse($this->stationList());
        // ok: vygl.php.symfony.permissive-cors
        $reply->headers->set('Access-Control-Allow-Origin', $this->getParameter('app.dashboard_origin'));
        // ok: vygl.php.symfony.permissive-cors
        $reply->headers->set('Access-Control-Allow-Methods', '*');
        return $reply;
    }
}
