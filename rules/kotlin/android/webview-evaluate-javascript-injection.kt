package com.example.app

import android.app.Activity
import android.os.Bundle
import android.webkit.WebView

class JsBridgeActivity : Activity() {

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        val webView = WebView(this)

        val page = getIntent().getStringExtra("page")
        // ruleid: vygl.kotlin.android.webview-evaluate-javascript-injection
        webView.evaluateJavascript("loadPage('$page')", null)

        val term = intent.getStringExtra("q")
        // ruleid: vygl.kotlin.android.webview-evaluate-javascript-injection
        webView.evaluateJavascript("search('" + term + "')")

        val deep = intent.data?.getQueryParameter("name")
        // ruleid: vygl.kotlin.android.webview-evaluate-javascript-injection
        webView.loadUrl("javascript:greet('$deep')")

        val token = savedInstanceState?.getString("token")
        // ruleid: vygl.kotlin.android.webview-evaluate-javascript-injection
        webView.evaluateJavascript("setToken('$token')", null)

        val safe = org.json.JSONObject.quote(getIntent().getStringExtra("page"))
        // ok: vygl.kotlin.android.webview-evaluate-javascript-injection
        webView.evaluateJavascript("loadPage($safe)", null)

        // ok: vygl.kotlin.android.webview-evaluate-javascript-injection
        webView.evaluateJavascript("loadPage('home')", null)
    }
}
