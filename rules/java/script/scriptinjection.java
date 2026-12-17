package fixtures.pricing;

import javax.script.Invocable;
import javax.script.ScriptEngine;
import javax.script.ScriptEngineManager;

public class DiscountFormulaRunner {

    private static final String BASE_FORMULA = "function rebate(total) { return total * 0.05; }";

    private final ScriptEngine jsEngine = new ScriptEngineManager().getEngineByName("javascript");
    private final Invocable jsCalls = (Invocable) jsEngine;

    // Caller-supplied text executed as script source.
    public void applyCustomFormula(String formulaText) throws Exception {
        // ruleid: vygl.java.script.scriptinjection
        jsEngine.eval(formulaText);
    }

    // Splicing the value into a larger script does not make it safer.
    public void applyThreshold(String threshold) throws Exception {
        String program = "var limit = " + threshold + "; limit > 100;";
        // ruleid: vygl.java.script.scriptinjection
        jsEngine.eval(program);
    }

    // Untrusted value handed to a script function.
    public Object rebateFor(String basketTotal) throws Exception {
        // ruleid: vygl.java.script.scriptinjection
        return jsCalls.invokeFunction("rebate", basketTotal);
    }

    // Only source text that ships with the application is evaluated.
    public void loadBuiltIns() throws Exception {
        // ok: vygl.java.script.scriptinjection
        jsEngine.eval("var VAT = 0.2;");
        // ok: vygl.java.script.scriptinjection
        jsEngine.eval(BASE_FORMULA);
    }

    // Fixed argument, nothing from the caller reaches the engine.
    public Object defaultRebate() throws Exception {
        // ok: vygl.java.script.scriptinjection
        return jsCalls.invokeFunction("rebate", 250);
    }
}
