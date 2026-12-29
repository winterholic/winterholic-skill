// Pure Swift fixture. No SwiftUI, device, or platform-specific behavior tested.
actor RequestGate {
    private var generation = 0
    private(set) var value: String? = nil

    func begin() -> Int {
        generation += 1
        return generation
    }

    func cancel() {
        generation += 1
    }

    func apply(_ result: String, token: Int) -> Bool {
        guard token == generation else { return false }
        value = result
        return true
    }
}

@main struct Fixture {
    static func main() async {
        let gate = RequestGate()
        let old = await gate.begin()
        let fresh = await gate.begin()
        let accepted = await gate.apply("fresh", token: fresh)
        let stale = await gate.apply("stale", token: old)
        let pending = await gate.begin()
        await gate.cancel()
        let cancelled = await gate.apply("cancelled", token: pending)
        let value = await gate.value
        precondition(accepted && !stale && !cancelled && value == "fresh")
        print("PASS Swift: latest response retained; stale and cancelled responses rejected")
        print("NOT_RUN: SwiftUI lifecycle, actual task scheduling, Apple device, Instruments")
    }
}
