using PetaPoco;

using System;

public class PetapocoRawqueryTaintAudit
{
    public void Bad(string taint)
    {
        // ruleid: vygl.csharp.injection.petapoco-rawquery-taint-audit
        db.Query<t>(taint);
    }

    public void Good()
    {
        // ok: vygl.csharp.injection.petapoco-rawquery-taint-audit
        db.Query<t>("safe");
    }

    // a value that is not a parameter is outside the audit premise
    public void Local()
    {
        string local = Environment.MachineName;
        // ok: vygl.csharp.injection.petapoco-rawquery-taint-audit
        db.Query<t>(local);
    }

    // a private helper fed from a request object: the caller's parameter is not a
    // tracked type, so the helper's own parameter is the only place the value shows
    public void ViaDto(System.Collections.Generic.KeyValuePair<int, string> dto)
    {
        Hidden(dto.Value);
    }

    private void Hidden(string hidden)
    {
        // ruleid: vygl.csharp.injection.petapoco-rawquery-taint-audit
        db.Query<t>(hidden);
    }
}

public static class PetapocoRawqueryTaintAuditExtensions
{
    // a private extension method is reached through a receiver (`self.Reach(x)`), which
    // intrafile analysis does not follow: its parameter is caller-supplied
    private static void Reach(this object self, string taint)
    {
        // ruleid: vygl.csharp.injection.petapoco-rawquery-taint-audit
        db.Query<t>(taint);
    }
}
