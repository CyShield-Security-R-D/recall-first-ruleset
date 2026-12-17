<?php

use yii\db\ActiveQuery;
use Yii;

function yii_create_command(): void
{
    $id = $_GET['id'];

    // ruleid: vygl.php.yii.db-raw-sql-injection
    $rows = Yii::$app->db->createCommand("SELECT * FROM users WHERE id = " . $id)->queryAll();
}

// Set by the web server, not by the client.
function yii_create_commandServerSetKey(): void
{
    $id = $_SERVER['DOCUMENT_ROOT'];

    // ok: vygl.php.yii.db-raw-sql-injection
    $rows = Yii::$app->db->createCommand("SELECT * FROM users WHERE id = " . $id)->queryAll();
}

// A request header is client input.
function yii_create_commandClientHeaderKey(): void
{
    $id = $_SERVER['HTTP_X_ORIGINAL_URL'];

    // ruleid: vygl.php.yii.db-raw-sql-injection
    $rows = Yii::$app->db->createCommand("SELECT * FROM users WHERE id = " . $id)->queryAll();
}

function yii_create_command_post(): void
{
    $name = Yii::$app->request->post('name');

    // ruleid: vygl.php.yii.db-raw-sql-injection
    $rows = Yii::$app->db->createCommand("SELECT * FROM users WHERE name = '" . $name . "'")->queryAll();
}

function yii_where_raw(ActiveQuery $q): void
{
    $status = $_REQUEST['status'];

    // ruleid: vygl.php.yii.db-raw-sql-injection
    $q->where("status = '" . $status . "'")->all();
}

function yii_andwhere_raw(ActiveQuery $q): void
{
    $col = Yii::$app->request->get('col');

    // ruleid: vygl.php.yii.db-raw-sql-injection
    $q->andWhere("created_at > '" . $col . "'")->all();
}

function yii_safe_params(): void
{
    $id = $_GET['id'];

    // ok: vygl.php.yii.db-raw-sql-injection
    $rows = Yii::$app->db->createCommand("SELECT * FROM users WHERE id = :id", [':id' => $id])->queryAll();
}

function yii_safe_array_where(ActiveQuery $q): void
{
    $id = $_GET['id'];

    // ok: vygl.php.yii.db-raw-sql-injection
    $q->where(['id' => $id])->all();
}

function yii_safe_static(): void
{
    // ok: vygl.php.yii.db-raw-sql-injection
    $rows = Yii::$app->db->createCommand("SELECT COUNT(*) FROM users")->queryScalar();
}
