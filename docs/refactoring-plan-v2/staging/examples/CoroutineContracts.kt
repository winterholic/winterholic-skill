import kotlinx.coroutines.*
fun main() = runBlocking {
    val ready = CompletableDeferred<Unit>()
    val cleaned = CompletableDeferred<Unit>()
    val job = launch {
        try { ready.complete(Unit); awaitCancellation() }
        finally { cleaned.complete(Unit) }
    }
    ready.await(); job.cancelAndJoin()
    check(cleaned.isCompleted && job.isCancelled)
    println("cancel_and_cleanup PASS")
    val source = mutableListOf(1, 2)
    val alias: List<Int> = source
    val snapshot = source.toList()
    source[0] = 9
    check(alias[0] == 9 && snapshot[0] == 1)
    println("read_only_alias PASS")
}
