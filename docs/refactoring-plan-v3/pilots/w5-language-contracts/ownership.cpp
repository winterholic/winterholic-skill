#include <cassert>
#include <memory>
#include <vector>
#include <string>
#include <string_view>
int main(){
 auto owner=std::make_shared<int>(7);std::weak_ptr<int> observer=owner;
 {auto hold=observer.lock();assert(hold&&*hold==7);owner.reset();assert(!observer.expired());}
 assert(observer.expired());assert(!observer.lock());
 std::vector<int> values{10};auto old_capacity=values.capacity();values.reserve(old_capacity+1);assert(values.capacity()>old_capacity);assert(values.at(0)==10); // reacquire by index, never dereference old views
 std::string backing="abc";std::string_view view(backing);std::string copy(view);backing[0]='x';assert(view=="xbc");assert(copy=="abc");
}
