package jdbc;

import javax.servlet.http.HttpServletRequest;

public class driver_class_from_input {

    public void loadDriver(HttpServletRequest req) throws Exception {
        String driver = req.getParameter("driver");
        // ruleid: vygl.java.jdbc.driver-class-from-input
        Class.forName(driver);
    }

    public void loadDriverInit(HttpServletRequest req, ClassLoader cl) throws Exception {
        String driver = req.getHeader("X-Driver");
        // ruleid: vygl.java.jdbc.driver-class-from-input
        Class.forName(driver, true, cl);
    }

    public void loadViaLoader(HttpServletRequest req, ClassLoader cl) throws Exception {
        String name = req.getParameter("cls");
        // ruleid: vygl.java.jdbc.driver-class-from-input
        cl.loadClass(name);
    }

    public void safeConstant() throws Exception {
        // ok: vygl.java.jdbc.driver-class-from-input
        Class.forName("org.postgresql.Driver");
    }
}
