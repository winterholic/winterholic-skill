#include <cassert>
#include <iostream>
#include <memory>
#include <stdexcept>
#include <vector>
struct Resource { int& released; ~Resource() { ++released; } };
int main() {
 int released=0;
 try { auto owner=std::make_unique<Resource>(released); throw std::runtime_error("fixture"); } catch(const std::runtime_error&) {}
 assert(released==1); std::cout<<"exception_cleanup PASS\n";
 auto owner=std::make_shared<int>(7); std::weak_ptr<int> observer=owner;
 { auto second=owner; owner.reset(); assert(!observer.expired()); }
 assert(observer.expired()); std::cout<<"shared_lifetime PASS\n";
 std::vector<int> values{1,2}; auto copy=values; values[0]=9;
 assert(copy[0]==1); std::cout<<"value_copy PASS\n";
}
