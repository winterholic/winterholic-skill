// Synthetic Java value contracts. No Spring/JPA/GC benchmark.
import java.math.BigDecimal;
import java.util.ArrayList;
import java.util.List;

public class ValueContracts {
    record Shallow(List<String> tags) {}
    record Snapshot(List<String> tags) {
        Snapshot { tags = List.copyOf(tags); }
    }
    static void check(boolean value, String label) {
        if (!value) throw new AssertionError(label);
    }
    public static void main(String[] args) {
        var input = new ArrayList<>(List.of("initial"));
        var shallow = new Shallow(input);
        var snapshot = new Snapshot(input);
        input.add("changed");
        check(shallow.tags().size() == 2, "record is not a deep copy");
        check(snapshot.tags().size() == 1, "snapshot changed");
        var a = new BigDecimal("1.0");
        var b = new BigDecimal("1.00");
        check(a.compareTo(b) == 0 && !a.equals(b), "decimal equality distinction");
        System.out.println("PASS Java: shallow record, defensive copy, decimal equality");
    }
}
