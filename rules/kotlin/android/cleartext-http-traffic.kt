package com.example.app

import java.net.URL
import okhttp3.Request
import retrofit2.Retrofit

class ApiClient {

    fun openConnection(): URL {
        // ruleid: vygl.kotlin.android.cleartext-http-traffic
        return URL("http://api.example.com/v1/profile")
    }

    fun buildRequest(): Request {
        // ruleid: vygl.kotlin.android.cleartext-http-traffic
        return Request.Builder().url("http://insecure.example.com/login").build()
    }

    fun retrofit(): Retrofit {
        // ruleid: vygl.kotlin.android.cleartext-http-traffic
        return Retrofit.Builder().baseUrl("http://api.example.com/").build()
    }

    fun secure(): URL {
        // ok: vygl.kotlin.android.cleartext-http-traffic
        return URL("https://api.example.com/v1/profile")
    }

    fun localDev(): Request {
        // ok: vygl.kotlin.android.cleartext-http-traffic
        return Request.Builder().url("http://localhost:8080/debug").build()
    }
}
