import kotlinx.coroutines.*

data class Note(val id: String, val text: String)
data class Screen(val selected: String?, val query: String)
fun restore(saved: Map<String, String>, notes: List<Note>): Screen {
    return Screen(saved["id"]?.takeIf { id -> notes.any { it.id == id } }, saved["query"] ?: "")
}
fun main() = runBlocking {
    val saved = mapOf("id" to "a", "query" to "ice")
    check(restore(saved, listOf(Note("b", "new"), Note("a", "updated"))) == Screen("a", "ice"))
    check(restore(saved, listOf(Note("b", "new"))) == Screen(null, "ice"))
    val entered = CompletableDeferred<Unit>()
    val cleaned = CompletableDeferred<Unit>()
    val worker = launch {
        try { entered.complete(Unit); awaitCancellation() }
        finally { cleaned.complete(Unit) }
    }
    entered.await(); worker.cancelAndJoin(); check(cleaned.isCompleted && worker.isCancelled)
    val gate = CompletableDeferred<Unit>()
    var revision = 0
    var result = ""
    val old = launch(start = CoroutineStart.UNDISPATCHED) {
        val mine = ++revision
        gate.await()
        if (mine == revision) result = "old"
    }
    ++revision; result = "new"; gate.complete(Unit); old.join()
    check(result == "new")
    println("Kotlin PASS: ID-based restore/deletion, coroutine cancellation cleanup, stale revision")
}
