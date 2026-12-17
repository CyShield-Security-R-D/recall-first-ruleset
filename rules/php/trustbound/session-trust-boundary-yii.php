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
