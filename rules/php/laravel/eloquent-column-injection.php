<?php

namespace App\Http\Controllers;

use Illuminate\Http\Request;
use Illuminate\Support\Facades\DB;

class ListController
{
    public function sortedList(Request $request)
    {
        $col = request()->get('sort');

        // ruleid: vygl.php.laravel.eloquent-column-injection
        $rows = DB::table('users')->orderBy($col)->get();

        return $rows;
    }

    public function groupedList(Request $request)
    {
        $group = request()->input('group');

        // ruleid: vygl.php.laravel.eloquent-column-injection
        $rows = DB::table('orders')->groupBy($group)->get();

        return $rows;
    }

    public function dynamicTable(Request $request)
    {
        $table = $_GET['from'];

        // ruleid: vygl.php.laravel.eloquent-column-injection
        $rows = DB::table(DB::raw('users'))->from($table)->get();

        return $rows;
    }

    // Set by the web server, not by the client.
    public function dynamicTableServerSetKey(Request $request)
    {
        $table = $_SERVER['DOCUMENT_ROOT'];

        // ok: vygl.php.laravel.eloquent-column-injection
        $rows = DB::table(DB::raw('users'))->from($table)->get();

        return $rows;
    }

    // A request header is client input.
    public function dynamicTableClientHeaderKey(Request $request)
    {
        $table = $_SERVER['HTTP_X_ORIGINAL_URL'];

        // ruleid: vygl.php.laravel.eloquent-column-injection
        $rows = DB::table(DB::raw('users'))->from($table)->get();

        return $rows;
    }

    public function pluckColumn(Request $request)
    {
        $col = $_POST['field'];

        // ruleid: vygl.php.laravel.eloquent-column-injection
        return DB::table('users')->pluck($col);
    }

    public function dynamicJoin(Request $request)
    {
        $rel = $_REQUEST['join_table'];

        // ruleid: vygl.php.laravel.eloquent-column-injection
        $rows = DB::table('orders')->join($rel, 'orders.user_id', '=', $rel . '.id')->get();

        return $rows;
    }

    public function safeAllowlist(Request $request)
    {
        $col = $request->get('sort');
        $allowed = ['name', 'created_at', 'email'];
        if (!in_array($col, $allowed, true)) {
            $col = 'name';
        }

        // ok: vygl.php.laravel.eloquent-column-injection
        $rows = DB::table('users')->orderBy($col)->get();

        return $rows;
    }

    public function safeStatic(Request $request)
    {
        // ok: vygl.php.laravel.eloquent-column-injection
        $rows = DB::table('users')->orderBy('name', 'asc')->get();

        return $rows;
    }
}
