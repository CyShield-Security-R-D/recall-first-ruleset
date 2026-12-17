import android.app.Activity
import android.content.Intent
import android.os.Bundle

class ExecActivity : Activity() {

    fun runFromExtra(intent: Intent) {
        val host = intent.getStringExtra("host")
        // ruleid: vygl.kotlin.android.command-injection
        Runtime.getRuntime().exec("ping -c 1 $host")
    }

    fun runFromExtraArray(intent: Intent) {
        val cmd = intent.getStringExtra("cmd")
        // ruleid: vygl.kotlin.android.command-injection
        Runtime.getRuntime().exec(arrayOf("sh", "-c", cmd))
    }

    fun runBuilderFromUri(intent: Intent) {
        val arg = intent.data?.getQueryParameter("arg")
        // ruleid: vygl.kotlin.android.command-injection
        ProcessBuilder("sh", "-c", "tar xf $arg").start()
    }

    fun runBuilderCommand(intent: Intent) {
        val arg = intent.getStringExtra("arg")
        val pb = ProcessBuilder()
        // ruleid: vygl.kotlin.android.command-injection
        pb.command("bash", "-c", arg)
        pb.start()
    }

    fun runFromBundle(bundle: Bundle) {
        val cmd = bundle.getString("cmd")
        // ruleid: vygl.kotlin.android.command-injection
        Runtime.getRuntime().exec(cmd)
    }

    fun runFromPathSegment(intent: Intent) {
        val seg = intent.data?.lastPathSegment
        // ruleid: vygl.kotlin.android.command-injection
        ProcessBuilder("sh", "-c", "cat $seg").start()
    }

    fun runCommonsExec(intent: Intent) {
        val arg = intent.getStringExtra("arg")
        // ruleid: vygl.kotlin.android.command-injection
        val cl = CommandLine.parse("tar xf $arg")
    }

    fun runZtExec(intent: Intent) {
        val arg = intent.getStringExtra("arg")
        // ruleid: vygl.kotlin.android.command-injection
        ProcessExecutor().command("sh", "-c", arg).execute()
    }

    fun runKotlinProcess(intent: Intent) {
        val arg = intent.getStringExtra("arg")
        // ruleid: vygl.kotlin.android.command-injection
        process("sh", "-c", arg)
    }

    fun runStringExecute(intent: Intent) {
        val cmd = intent.getStringExtra("cmd")!!
        // ruleid: vygl.kotlin.android.command-injection
        cmd.execute()
    }

    fun safeConstant() {
        // ok: vygl.kotlin.android.command-injection
        Runtime.getRuntime().exec(arrayOf("logcat", "-d"))
    }
}
