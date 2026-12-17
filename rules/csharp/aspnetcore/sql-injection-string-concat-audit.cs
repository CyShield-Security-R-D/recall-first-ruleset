using System;

public class SqlInjectionStringConcatAudit
{
    public void Bad(string taint)
    {
        // ruleid: vygl.csharp.aspnetcore.sql-injection-string-concat-audit
        new SqlCommand(taint);
    }

    public void Good()
    {
        // ok: vygl.csharp.aspnetcore.sql-injection-string-concat-audit
        new SqlCommand("safe");
    }
}
