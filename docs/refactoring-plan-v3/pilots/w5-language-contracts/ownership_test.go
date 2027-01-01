package contracts
import("context";"testing";"time")
func stream(ctx context.Context, out chan<- int, ready chan<- struct{}, done chan<- struct{}) {
 defer close(done); defer close(out)
 close(ready)
 select {case out <- 42: case <-ctx.Done():}
}
func TestCancellationReleasesBlockedProducer(t *testing.T) {
 ctx,cancel:=context.WithCancel(context.Background()); defer cancel()
 out:=make(chan int); ready:=make(chan struct{}); done:=make(chan struct{})
 go stream(ctx,out,ready,done)
 <-ready; cancel()
 select {case <-done: case <-time.After(time.Second): t.Fatal("producer did not exit")}
 if _,ok:=<-out;ok {t.Fatal("output not closed")}
}
func TestClosedReceiveAndSliceAlias(t *testing.T) {
 ch:=make(chan int);close(ch);if v,ok:=<-ch;v!=0||ok {t.Fatal("closed receive")}
 a:=make([]int,1,2); a[0]=1;b:=append(a,2);b[0]=3;if a[0]!=3 {t.Fatal("expected alias")}
 c:=append([]int(nil),a...);c[0]=4;if a[0]!=3 {t.Fatal("copy must detach")}
}
