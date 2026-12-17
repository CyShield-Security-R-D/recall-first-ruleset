package com.example.app

import android.app.Activity
import android.content.Intent
import android.os.Bundle

class ProxyActivity : Activity() {

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)

        val forward = getIntent().getParcelableExtra<Intent>("next")
        // ruleid: vygl.kotlin.android.implicit-intent-redirection
        startActivity(forward)

        val svc = getIntent().getParcelableExtra<Intent>("svc")
        // ruleid: vygl.kotlin.android.implicit-intent-redirection
        startService(svc)
    }

    fun safeLaunch() {
        val explicit = Intent(this, ProxyActivity::class.java)
        // ok: vygl.kotlin.android.implicit-intent-redirection
        startActivity(explicit)
    }
}
