package com.example.app

import android.content.BroadcastReceiver
import android.content.Context
import android.content.IntentFilter
import androidx.core.content.ContextCompat

class ReceiverRegistrar(private val context: Context) {

    fun registerDefault(receiver: BroadcastReceiver, filter: IntentFilter) {
        // ruleid: vygl.kotlin.android.exported-receiver-no-permission
        context.registerReceiver(receiver, filter)
    }

    fun registerExported(receiver: BroadcastReceiver, filter: IntentFilter) {
        // ruleid: vygl.kotlin.android.exported-receiver-no-permission
        context.registerReceiver(receiver, filter, Context.RECEIVER_EXPORTED)
    }

    fun registerInternal(receiver: BroadcastReceiver, filter: IntentFilter) {
        // ok: vygl.kotlin.android.exported-receiver-no-permission
        ContextCompat.registerReceiver(
            context, receiver, filter, ContextCompat.RECEIVER_NOT_EXPORTED
        )
    }

    fun registerWithPermission(receiver: BroadcastReceiver, filter: IntentFilter) {
        // ok: vygl.kotlin.android.exported-receiver-no-permission
        context.registerReceiver(receiver, filter, "com.example.app.PRIVATE", null)
    }
}
