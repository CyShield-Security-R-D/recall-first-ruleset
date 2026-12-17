<?php

namespace App\Http\Controllers;

use Illuminate\Http\Request;
use Illuminate\Support\Facades\DB;

class ReportController extends Controller
{
    public function search(Request $request)
    {
        $name = $request->input('name');

        // ruleid: vygl.php.laravel.db-raw-sql-injection
        $users = DB::table('users')->whereRaw("name = '" . $name . "'")->get();

        return $users;
    }

    // Set by the web server, not by the client.
    public function searchServerSetKey(Request $request)
    {
        $name = $_SERVER['DOCUMENT_ROOT'];

        // ok: vygl.php.laravel.db-raw-sql-injection
        $users = DB::table('users')->whereRaw("name = '" . $name . "'")->get();

        return $users;
    }

    // A request header is client input.
    public function searchClientHeaderKey(Request $request)
    {
        $name = $_SERVER['HTTP_X_ORIGINAL_URL'];

        // ruleid: vygl.php.laravel.db-raw-sql-injection
        $users = DB::table('users')->whereRaw("name = '" . $name . "'")->get();

        return $users;
    }

    // A parameter declared with a request type is request data under any name.
    public function searchTypedOtherName(Request $incoming)
    {
        $name = $incoming->input('name');

        // ruleid: vygl.php.laravel.db-raw-sql-injection
        $users = DB::table('users')->whereRaw("name = '" . $name . "'")->get();

        return $users;
    }

    // A registry / container / cache accessor is not request data.
    public function searchNonRequestReceiver(Request $request)
    {
        $name = $this->registry->input('name');

        // ok: vygl.php.laravel.db-raw-sql-injection
        $users = DB::table('users')->whereRaw("name = '" . $name . "'")->get();

        return $users;
    }

    // A request object held in a local under another name is still request data.
    public function searchRequestHeldInLocal(Request $request)
    {
        $held = $this->requestStack->getCurrentRequest();

        $name = $held->input('name');

        // ruleid: vygl.php.laravel.db-raw-sql-injection
        $users = DB::table('users')->whereRaw("name = '" . $name . "'")->get();

        return $users;
    }

    // So is the request resolved from the container by its service name.
    public function searchRequestFromContainer(Request $request)
    {
        $name = app('request')->input('name');

        // ruleid: vygl.php.laravel.db-raw-sql-injection
        $users = DB::table('users')->whereRaw("name = '" . $name . "'")->get();

        return $users;
    }

    // A local assigned from something that is not a request stays untracked.
    public function searchRegistryHeldInLocal(Request $request)
    {
        $held = $this->registry;

        $name = $held->input('name');

        // ok: vygl.php.laravel.db-raw-sql-injection
        $users = DB::table('users')->whereRaw("name = '" . $name . "'")->get();

        return $users;
    }

    public function order(Request $request)
    {
        // ruleid: vygl.php.laravel.db-raw-sql-injection
        $rows = DB::table('orders')->orderByRaw($request->query('sort'))->get();

        return $rows;
    }

    public function stat(Request $request)
    {
        $col = $request->get('col');

        // ruleid: vygl.php.laravel.db-raw-sql-injection
        $rows = DB::select("SELECT " . $col . " FROM metrics");

        return $rows;
    }

    public function unprepared(Request $request)
    {
        $filter = $request->get('filter');

        // ruleid: vygl.php.laravel.db-raw-sql-injection
        DB::unprepared("DELETE FROM logs WHERE filter = '" . $filter . "'");
    }

    public function dbInsert(Request $request)
    {
        $val = $request->post('val');

        // ruleid: vygl.php.laravel.db-raw-sql-injection
        DB::insert("INSERT INTO events (val) VALUES ('" . $val . "')");
    }

    public function dbUpdate(Request $request)
    {
        $status = $request->cookie('status');

        // ruleid: vygl.php.laravel.db-raw-sql-injection
        DB::update("UPDATE orders SET status = '" . $status . "' WHERE 1=1");
    }

    public function fromRaw(Request $request)
    {
        $src = $request->header('X-Source');

        // ruleid: vygl.php.laravel.db-raw-sql-injection
        $rows = DB::table(DB::raw($src))->get();

        return $rows;
    }

    public function havingRaw(Request $request)
    {
        $cond = $request->input('having');

        // ruleid: vygl.php.laravel.db-raw-sql-injection
        $rows = DB::table('orders')->groupBy('status')->orHavingRaw($cond)->get();

        return $rows;
    }

    public function safeBinding(Request $request)
    {
        $name = $request->input('name');

        // ok: vygl.php.laravel.db-raw-sql-injection
        $users = DB::table('users')->whereRaw('name = ?', [$name])->get();

        return $users;
    }

    public function safeBuilder(Request $request)
    {
        $name = $request->input('name');

        // ok: vygl.php.laravel.db-raw-sql-injection
        $users = DB::table('users')->where('name', $name)->get();

        return $users;
    }
}
