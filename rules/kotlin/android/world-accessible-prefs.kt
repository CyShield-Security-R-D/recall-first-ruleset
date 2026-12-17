package com.example.app

import android.content.Context

class PrefsStore(val context: Context) {

    fun load() {
        // ruleid: vygl.kotlin.android.world-accessible-prefs
        val prefs = context.getSharedPreferences("auth", Context.MODE_WORLD_READABLE)

        // ruleid: vygl.kotlin.android.world-accessible-prefs
        val out = context.openFileOutput("token.txt", Context.MODE_WORLD_WRITEABLE)
        out.close()
    }

    fun safeLoad() {
        // ok: vygl.kotlin.android.world-accessible-prefs
        val prefs = context.getSharedPreferences("auth", Context.MODE_PRIVATE)
    }
}
