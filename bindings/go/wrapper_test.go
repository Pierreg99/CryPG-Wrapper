package wrapper
import "testing"
func TestAdd(t *testing.T) {
    if n,e:=Add(-42,2);e!=nil||n!=-40 {t.Fatal(n,e)}
    if _,e:=Add(2147483647,1);e==nil {t.Fatal("overflow accepted")}
}
