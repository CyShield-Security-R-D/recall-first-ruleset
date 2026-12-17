package com.example.app

import android.webkit.WebView
import android.webkit.JavascriptInterface

class WebViewActivity {

    fun setupBridge(webView: WebView) {
        // ruleid: vygl.kotlin.android.webview-javascript-interface
        webView.getSettings().setJavaScriptEnabled(true)
        // ruleid: vygl.kotlin.android.webview-javascript-interface
        webView.addJavascriptInterface(NativeBridge(), "Android")
    }

    fun safeWebView(webView: WebView) {
        // ok: vygl.kotlin.android.webview-javascript-interface
        webView.getSettings().setJavaScriptEnabled(false)
        webView.loadUrl("https://trusted.example.com")
    }

    class NativeBridge {
        @JavascriptInterface
        fun getToken(): String = "secret"
    }
}
