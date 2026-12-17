package com.example.app

import android.app.Activity
import android.database.sqlite.SQLiteDatabase
import android.database.sqlite.SQLiteQueryBuilder
import android.net.Uri
import android.os.Bundle

class UserStore : Activity() {

    lateinit var db: SQLiteDatabase

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)

        val name = getIntent().getStringExtra("name")
        // ruleid: vygl.kotlin.android.sqlite-injection
        val cursor = db.rawQuery("SELECT * FROM users WHERE name = '" + name + "'", null)

        val id = getIntent().getStringExtra("id")
        // ruleid: vygl.kotlin.android.sqlite-injection
        db.execSQL("DELETE FROM users WHERE id = " + id)

        val rqf = intent.getStringExtra("f")
        // ruleid: vygl.kotlin.android.sqlite-injection
        db.rawQueryWithFactory(null, "SELECT * FROM t WHERE c = '$rqf'", null, "t")

        val sel = intent.getStringExtra("sel")
        // ruleid: vygl.kotlin.android.sqlite-injection
        db.query("users", null, "name = '$sel'", null, null, null, null)

        val del = intent.getStringExtra("del")
        // ruleid: vygl.kotlin.android.sqlite-injection
        db.delete("users", "name = '$del'", null)

        val upd = intent.getStringExtra("upd")
        // ruleid: vygl.kotlin.android.sqlite-injection
        db.update("users", null, "id = $upd", null)

        val where = Uri.parse(intent.dataString).getQueryParameter("w")
        val qb = SQLiteQueryBuilder()
        // ruleid: vygl.kotlin.android.sqlite-injection
        qb.appendWhere("owner = '$where'")

        val tbl = intent.getStringExtra("tbl")
        // ruleid: vygl.kotlin.android.sqlite-injection
        qb.setTables(tbl)

        cursor.close()
    }

    fun safeLookup(name: String) {
        // ok: vygl.kotlin.android.sqlite-injection
        db.rawQuery("SELECT * FROM users WHERE name = ?", arrayOf(name))
    }
}
