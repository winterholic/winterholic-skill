# W5-D1 focused executable contracts
Run from this directory; keep generated binaries/jars in a temporary directory.
- Go: GO111MODULE=off go test -race -v ownership_test.go
- C++: g++ -std=c++20 -Wall -Wextra -Werror -fsanitize=address,undefined -o /tmp/w5-ownership ownership.cpp && /tmp/w5-ownership; remove binary after use.
- Kotlin: set COROUTINES_JAR to a local compatible kotlinx-coroutines-core-jvm jar; kotlinc -cp "$COROUTINES_JAR" CoroutineContracts.kt -include-runtime -d /tmp/w5-kotlin.jar && java -cp "/tmp/w5-kotlin.jar:$COROUTINES_JAR" CoroutineContractsKt; remove jar after use.
- Python: python3 -B -m unittest -v test_contracts.py (local POSIX/Linux filesystem expected).
These are focused cases, not proof of complete language/runtime support, memory safety, crash durability or model skill effectiveness.
