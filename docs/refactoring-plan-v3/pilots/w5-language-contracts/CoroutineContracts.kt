import kotlinx.coroutines.*
fun main() = runBlocking {
    val started = CompletableDeferred<Unit>()
    val cleaned = CompletableDeferred<Unit>()
    val worker = launch {
        try { started.complete(Unit); awaitCancellation() }
        catch (e: CancellationException) { throw e }
        finally { cleaned.complete(Unit) }
    }
    started.await(); worker.cancelAndJoin(); check(cleaned.isCompleted && worker.isCancelled)
    val backing = mutableListOf(1)
    val readOnly: List<Int> = backing
    val snapshot = backing.toList()
    backing.add(2)
    check(readOnly.size == 2 && snapshot.size == 1)
    println("KOTLIN_PASS")
}
