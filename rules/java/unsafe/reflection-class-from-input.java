import javax.servlet.http.HttpServletRequest;

public class ReflectionClassFromInput {
    public void badEnv() throws Exception {
        String data = System.getenv("ADD");
        // ruleid: vygl.java.unsafe.reflection-class-from-input
        Class<?> c = Class.forName(data);
    }

    public void badRequest(HttpServletRequest request) throws Exception {
        String data = request.getParameter("cls");
        // ruleid: vygl.java.unsafe.reflection-class-from-input
        Class<?> c = Class.forName(data);
    }

    public void good() throws Exception {
        // ok: vygl.java.unsafe.reflection-class-from-input
        Class<?> c = Class.forName("com.example.Known");
    }

    interface NameFilter { void check(String name); }

    public Class<?> goodValidated(NameFilter filter, String className) throws Exception {
        filter.check(className);
        // ok: vygl.java.unsafe.reflection-class-from-input
        return Class.forName(className);
    }

    public Class<?> goodAllowList(java.util.Set<String> allowed, String className) throws Exception {
        if (!allowed.contains(className)) {
            throw new IllegalArgumentException("class not allowed");
        }
        // ok: vygl.java.unsafe.reflection-class-from-input
        return Class.forName(className);
    }

    public Class<?> badNullCheckOnly(String className) throws Exception {
        java.util.Objects.requireNonNull(className);
        checkNotNull(className);
        // ruleid: vygl.java.unsafe.reflection-class-from-input
        return Class.forName(className);
    }

    public Class<?> badValidatedOtherValue(NameFilter filter, String other, String className) throws Exception {
        filter.check(other);
        // ruleid: vygl.java.unsafe.reflection-class-from-input
        return Class.forName(className);
    }

    // A check / validate call that does not say it restricts the class (a length or
    // permission check, a request validator) is not an allow-list.
    public Class<?> badUnrelatedValidators(Object request, String user, String className) throws Exception {
        validateLength(className);
        checkPermission(user, className);
        requestValidator.validateRequest(request, className);
        // ruleid: vygl.java.unsafe.reflection-class-from-input
        return Class.forName(className);
    }

    public Class<?> goodNamedClassValidator(String className) throws Exception {
        ensureClassAllowed(className);
        // ok: vygl.java.unsafe.reflection-class-from-input
        return Class.forName(className);
    }

    private static void checkNotNull(Object o) { }
}
