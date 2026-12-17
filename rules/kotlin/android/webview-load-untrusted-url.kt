package com.example.app

import android.app.Activity
import android.os.Bundle
import android.webkit.WebView

class BrowserActivity : Activity() {

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        val webView = WebView(this)

        val target = getIntent().getStringExtra("url")
        // ruleid: vygl.kotlin.android.webview-load-untrusted-url
        webView.loadUrl(target)

        val uri = getIntent().getData()
        // ruleid: vygl.kotlin.android.webview-load-untrusted-url
        webView.loadUrl(uri.toString())

        val html = getIntent().getStringExtra("html")
        // ruleid: vygl.kotlin.android.webview-load-untrusted-url
        webView.loadDataWithBaseURL("https://app.example.com", html, "text/html", "utf-8", null)

        val deep = getIntent().getData()?.getQueryParameter("u")
        // ruleid: vygl.kotlin.android.webview-load-untrusted-url
        webView.loadUrl(deep.toString())

        val arg = getIntent().getExtras()?.getString("target")
        // ruleid: vygl.kotlin.android.webview-load-untrusted-url
        webView.postUrl(arg.toString(), ByteArray(0))

        // ok: vygl.kotlin.android.webview-load-untrusted-url
        webView.loadUrl("https://app.example.com/home")
    }
}
