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
}
