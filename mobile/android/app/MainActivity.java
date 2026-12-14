package crypg.demo;
import android.app.Activity;
import android.os.Bundle;
import android.widget.TextView;
import crypg.Wrapper;

public final class MainActivity extends Activity {
    @Override public void onCreate(Bundle state) {
        super.onCreate(state);
        TextView view=new TextView(this);
        view.setTextSize(24);
        try {
            int value=Wrapper.add(20,22);
            if(value!=42)throw new IllegalStateException("ABI result");
            try {
                Wrapper.add(Integer.MAX_VALUE,1);
                throw new IllegalStateException("overflow accepted");
            } catch(ArithmeticException expected) { /* expected */ }
            view.setText("CryPG Wrapper ABI: "+value+" | overflow rejected");
        } catch(RuntimeException | LinkageError failure) {
            view.setText("CryPG Wrapper ABI check failed");
        }
        setContentView(view);
    }
}
