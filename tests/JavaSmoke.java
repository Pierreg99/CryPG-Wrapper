import crypg.Wrapper;
public class JavaSmoke {
    public static void main(String[] args) {
        if(Wrapper.add(-42,2)!=-40) throw new AssertionError();
        try { Wrapper.add(Integer.MAX_VALUE,1); } catch(ArithmeticException expected) { return; }
        throw new AssertionError("overflow accepted");
    }
}
