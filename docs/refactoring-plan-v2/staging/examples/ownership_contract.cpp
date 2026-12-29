// Synthetic C++ ownership contracts. No ABI or production safety claim.
#include <cassert>
#include <iostream>
#include <memory>
#include <stdexcept>
struct Resource {
    int& live;
    explicit Resource(int& count) : live(count) { ++live; }
    ~Resource() { --live; }
    Resource(const Resource&) = delete;
    Resource& operator=(const Resource&) = delete;
};
int main() {
    int live = 0;
    try {
        auto owner = std::make_unique<Resource>(live);
        Resource* view = owner.get();
        auto moved = std::move(owner);
        assert(!owner && moved.get() == view && live == 1);
        throw std::runtime_error("synthetic error");
    } catch (const std::runtime_error&) {
        assert(live == 0);
    }
    std::cout << "PASS C++: ownership transfer, non-owning view, exception cleanup\n";
}
