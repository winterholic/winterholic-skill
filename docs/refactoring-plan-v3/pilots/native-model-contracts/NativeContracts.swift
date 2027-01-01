import Foundation

actor Gate {
    private var continuation: CheckedContinuation<Void, Never>?
    private var ready = false
    func wait() async {
        await withCheckedContinuation { c in continuation = c; ready = true }
    }
    func started() -> Bool { ready }
    func release() { continuation?.resume(); continuation = nil }
}
actor Search {
    private var revision = 0
    private var result = ""
    func load(_ value: String, gate: Gate? = nil) async -> Bool {
        revision += 1
        let mine = revision
        if let gate { await gate.wait() }
        guard mine == revision, !Task.isCancelled else { return false }
        result = value
        return true
    }
    func current() -> String { result }
}
@main struct Run {
    static func main() async {
        let search = Search()
        let gate = Gate()
        let old = Task { await search.load("old", gate: gate) }
        while !(await gate.started()) { await Task.yield() }
        let fresh = await search.load("new")
        precondition(fresh)
        await gate.release()
        let stale = await old.value
        let current = await search.current()
        precondition(!stale && current == "new")
        let cancelGate = Gate()
        let cancelled = Task { await search.load("cancelled", gate: cancelGate) }
        while !(await cancelGate.started()) { await Task.yield() }
        cancelled.cancel()
        await cancelGate.release()
        let accepted = await cancelled.value
        let afterCancel = await search.current()
        precondition(!accepted && afterCancel == "new")
        print("Swift PASS: actor reentrancy, stale result rejection, cooperative cancellation")
    }
}
