package com.example.app

import android.app.Activity
import android.content.ContentResolver
import android.net.Uri
import android.os.Bundle

class ContactsReader : Activity() {

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        val resolver: ContentResolver = getContentResolver()
        val uri = Uri.parse("content://com.example.provider/items")

        val filter = getIntent().getStringExtra("filter")
        // ruleid: vygl.kotlin.android.content-provider-injection
        val cursor = resolver.query(uri, null, "name = '" + filter + "'", null, null)

        val upd = intent.getStringExtra("upd")
        // ruleid: vygl.kotlin.android.content-provider-injection
        resolver.update(uri, null, "id = $upd", null)

        val del = intent.getStringExtra("del")
        // ruleid: vygl.kotlin.android.content-provider-injection
        resolver.delete(uri, "name = '$del'", null)

        cursor?.close()
    }

    fun safeQuery(resolver: ContentResolver, uri: Uri, filter: String) {
        // ok: vygl.kotlin.android.content-provider-injection
        resolver.query(uri, null, "name = ?", arrayOf(filter), null)
    }
}
