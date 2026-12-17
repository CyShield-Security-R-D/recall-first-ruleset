package com.example.app

import android.content.Context
import android.os.Environment
import java.io.File

class StorageHelper(val context: Context) {

    fun writeToken(token: String) {
        // ruleid: vygl.kotlin.android.sensitive-external-storage
        val dir = Environment.getExternalStorageDirectory()
        File(dir, "token.txt").writeText(token)

        // ruleid: vygl.kotlin.android.sensitive-external-storage
        val appDir = context.getExternalFilesDir(null)
        File(appDir, "session.dat").writeText(token)
    }

    fun writeInternal(token: String) {
        // ok: vygl.kotlin.android.sensitive-external-storage
        val dir = context.filesDir
        File(dir, "token.txt").writeText(token)
    }
}
