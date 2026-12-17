package com.example.app

import android.util.Log

class AuthLogger {

    private val tag = "Auth"

    fun onLogin(password: String, token: String) {
        // ruleid: vygl.kotlin.android.sensitive-data-logging
        Log.d(tag, "submitting password=" + password)
        // ruleid: vygl.kotlin.android.sensitive-data-logging
        Log.e(tag, "received auth token: $token")
    }

    fun onSuccess(username: String, itemCount: Int) {
        // ok: vygl.kotlin.android.sensitive-data-logging
        Log.i(tag, "user logged in: $username")
        // ok: vygl.kotlin.android.sensitive-data-logging
        Log.d(tag, "loaded $itemCount items")
    }
}
