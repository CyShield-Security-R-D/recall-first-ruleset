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
}
