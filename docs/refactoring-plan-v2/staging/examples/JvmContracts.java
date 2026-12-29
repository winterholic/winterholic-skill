import java.math.BigDecimal;
import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.AtomicInteger;

class JvmContracts {
    record Raw(List<String> items) {}
    record Safe(List<String> items) { Safe { items = List.copyOf(items); } }
    static void check(String name, boolean pass) {
        if (!pass) throw new AssertionError(name);
        System.out.println(name + " PASS");
    }
    public static void main(String[] args) throws Exception {
        var input = new ArrayList<>(List.of("a"));
        var raw = new Raw(input);
        var safe = new Safe(input);
        input.add("b");
        check("record_alias", raw.items().size() == 2);
        check("defensive_copy", safe.items().size() == 1);
        var a = new BigDecimal("1.0");
        var b = new BigDecimal("1.00");
        check("scale_contract", !a.equals(b) && a.compareTo(b) == 0);
        var permits = new Semaphore(2);
        var active = new AtomicInteger();
        var peak = new AtomicInteger();
        var done = new AtomicInteger();
        try (var executor = Executors.newVirtualThreadPerTaskExecutor()) {
            var tasks = new ArrayList<Future<Boolean>>();
            for (int i=0; i<8; i++) tasks.add(executor.submit(() -> {
                permits.acquire();
                try {
                    int n = active.incrementAndGet();
                    peak.accumulateAndGet(n, Math::max);
                    done.incrementAndGet();
                    return Thread.currentThread().isVirtual();
                } finally { active.decrementAndGet(); permits.release(); }
            }));
            for (var task: tasks) if (!task.get()) throw new AssertionError("virtual thread");
        }
        check("virtual_task_count", done.get() == 8);
        check("separate_resource_limit", peak.get() <= 2 && active.get() == 0 && permits.availablePermits() == 2);
    }
}
