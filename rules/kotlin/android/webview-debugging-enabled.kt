package com.example.app

import android.webkit.WebView

class WebViewConfig {

    fun enableGlobally() {
        // ruleid: vygl.kotlin.android.webview-debugging-enabled
        WebView.setWebContentsDebuggingEnabled(true)
    }

    fun enableOnInstance(webView: WebView) {
        // ruleid: vygl.kotlin.android.webview-debugging-enabled
        webView.setWebContentsDebuggingEnabled(true)
    }

    fun gatedOnBuildType() {
        // ok: vygl.kotlin.android.webview-debugging-enabled
        WebView.setWebContentsDebuggingEnabled(BuildConfig.DEBUG)
    }
}
