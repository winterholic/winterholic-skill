import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.AtomicInteger;

public class RuntimeContracts {
    record Shallow(List<String> values) {}
    record Snapshot(List<String> values) {
        Snapshot { values = List.copyOf(values); }
    }
    record ArrayValue(int[] values) {}
    static void check(boolean b) { if (!b) throw new AssertionError(); }
    public static void main(String[] args) throws Exception {
        var list = new ArrayList<>(List.of("a"));
        var shallow = new Shallow(list);
        var snapshot = new Snapshot(list);
        list.add("b");
        check(shallow.values().size() == 2 && snapshot.values().size() == 1);
        check(snapshot.equals(new Snapshot(List.of("a"))));
        check(!new ArrayValue(new int[]{1}).equals(new ArrayValue(new int[]{1})));
        var sideEffect = new AtomicInteger();
        Optional.of("x").orElse("fallback" + sideEffect.incrementAndGet());
        check(sideEffect.get() == 1);
        Optional.of("x").orElseGet(() -> "fallback" + sideEffect.incrementAndGet());
        check(sideEffect.get() == 1);
        var permits = new Semaphore(2);
        var active = new AtomicInteger();
        var peak = new AtomicInteger();
        try (var executor = Executors.newVirtualThreadPerTaskExecutor()) {
            var futures = new ArrayList<Future<Integer>>();
            for (int i = 0; i < 12; i++) futures.add(executor.submit(() -> {
                check(Thread.currentThread().isVirtual());
                permits.acquire();
                try {
                    peak.accumulateAndGet(active.incrementAndGet(), Math::max);
                    Thread.sleep(10);
                    return 1;
                } finally { active.decrementAndGet(); permits.release(); }
            }));
            int done = 0;
            for (var future : futures) done += future.get();
            check(done == 12 && active.get() == 0 && peak.get() <= 2);
        }
        System.out.println("Java PASS: shallow/snapshot/array equality, eager/lazy Optional, virtual-thread resource cap");
    }
}
