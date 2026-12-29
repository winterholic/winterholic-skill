package pipeline
import ("context"; "testing"; "time")
func TestEarlyExit(t *testing.T) {
 ctx,cancel:=context.WithCancel(context.Background()); defer cancel()
 out:=make(chan int); done:=make(chan struct{})
 go func(){ defer close(done); defer close(out); for i:=0;i<100;i++ { select { case out<-i: case <-ctx.Done(): return } } }()
 if n:=<-out;n!=0 { t.Fatal(n) }; cancel()
 select { case <-done: case <-time.After(time.Second): t.Fatal("producer did not exit") }
 if _,ok:=<-out;ok {t.Fatal("output must be closed")}
}
func TestSliceOwnership(t *testing.T) {
 a:=[]int{1,2}; alias:=a[:1]; snapshot:=append([]int(nil),alias...); a[0]=9
 if alias[0]!=9 || snapshot[0]!=1 {t.Fatal("alias/copy mismatch")}
}
