package com.example.app

import android.app.PendingIntent
import android.content.Context
import android.content.Intent

class NotificationFactory(private val context: Context) {

    fun mutableExplicit(intent: Intent): PendingIntent {
        // ruleid: vygl.kotlin.android.mutable-pending-intent
        return PendingIntent.getActivity(context, 0, intent, PendingIntent.FLAG_MUTABLE)
    }

    fun missingImmutableFlag(intent: Intent): PendingIntent {
        // ruleid: vygl.kotlin.android.mutable-pending-intent
        return PendingIntent.getBroadcast(context, 0, intent, PendingIntent.FLAG_UPDATE_CURRENT)
    }

    fun immutable(intent: Intent): PendingIntent {
        // ok: vygl.kotlin.android.mutable-pending-intent
        return PendingIntent.getActivity(context, 0, intent, PendingIntent.FLAG_IMMUTABLE)
    }

    fun immutableCombined(intent: Intent): PendingIntent {
        // ok: vygl.kotlin.android.mutable-pending-intent
        return PendingIntent.getService(
            context, 0, intent, PendingIntent.FLAG_UPDATE_CURRENT or PendingIntent.FLAG_IMMUTABLE
        )
    }
}
