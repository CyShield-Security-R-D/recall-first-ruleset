package com.example.app

import android.webkit.WebView

class WebViewFileAccess {

    fun configure(webView: WebView) {
        val settings = webView.getSettings()

        // ruleid: vygl.kotlin.android.webview-file-access
        settings.setAllowUniversalAccessFromFileURLs(true)

        // ruleid: vygl.kotlin.android.webview-file-access
        settings.setAllowFileAccessFromFileURLs(true)

        // ruleid: vygl.kotlin.android.webview-file-access
        settings.allowFileAccess = true

        // ok: vygl.kotlin.android.webview-file-access
        settings.setAllowFileAccess(false)
        // ok: vygl.kotlin.android.webview-file-access
        settings.setAllowUniversalAccessFromFileURLs(false)
    }
}
