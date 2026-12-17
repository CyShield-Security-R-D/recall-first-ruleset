<?php

// ========================================================================
// CWE-501 Trust Boundary Violation — Yii2 session sinks
// ========================================================================

class Yii2SessionController extends \yii\web\Controller
{
    // ---- Yii::$app->session->set from request->get ----
    public function actionStore()
    {
        // ruleid: vygl.php.trustbound.session-trust-boundary-yii
        Yii::$app->session->set('role', Yii::$app->request->get('role'));
    }

    // Set by the web server, not by the client.
    public function actionStoreServerSetKey()
    {
        // ok: vygl.php.trustbound.session-trust-boundary-yii
        Yii::$app->session->set('role', $_SERVER['DOCUMENT_ROOT']);
    }

    // A request header is client input.
    public function actionStoreClientHeaderKey()
    {
        // ruleid: vygl.php.trustbound.session-trust-boundary-yii
        Yii::$app->session->set('role', $_SERVER['HTTP_X_ORIGINAL_URL']);
    }

    // ---- Yii::$app->session->offsetSet from post ----
    public function actionStoreOffset()
    {
        $perm = Yii::$app->request->post('perm');
        // ruleid: vygl.php.trustbound.session-trust-boundary-yii
        Yii::$app->session->offsetSet('perm', $perm);
    }

    // ---- $session->set via local variable ----
    public function actionStoreVar()
    {
        $session = Yii::$app->session;
        // ruleid: vygl.php.trustbound.session-trust-boundary-yii
        $session->set('username', Yii::$app->request->get('username'));
    }

    // ---- ok: (int) cast ----
    public function actionSafePage()
    {
        // ok: vygl.php.trustbound.session-trust-boundary-yii
        Yii::$app->session->set('page', (int)Yii::$app->request->get('page'));
    }
}

function trustbound_session_trust_boundary_yii_non_session_receiver($response, $cache): void
{
    // a response header bag / cache / registry is not the session store
    // ok: vygl.php.trustbound.session-trust-boundary-yii
    $response->headers->set('X-Role', $_GET['role']);

    // ok: vygl.php.trustbound.session-trust-boundary-yii
    $cache->set('role', $_GET['role']);
}

function trustbound_session_trust_boundary_yii_session_receiver($session, $ctx): void
{
    // ruleid: vygl.php.trustbound.session-trust-boundary-yii
    $session->set('role', $_GET['role']);

    // ruleid: vygl.php.trustbound.session-trust-boundary-yii
    $ctx->userSession->set('role', $_GET['role']);
}

function trustbound_session_trust_boundary_yii_session_held_in_local($request, $registry): void
{
    // the session held in a local under another name is still the session store
    $store = $request->getSession();
    // ruleid: vygl.php.trustbound.session-trust-boundary-yii
    $store->set('role', $_GET['role']);

    // so is the session resolved from the container by its service name
    // ruleid: vygl.php.trustbound.session-trust-boundary-yii
    app('session')->set('role', $_GET['role']);

    // a local assigned from something that is not a session stays unreported
    $bag = $registry->lookup('prefs');
    // ok: vygl.php.trustbound.session-trust-boundary-yii
    $bag->set('role', $_GET['role']);
}
