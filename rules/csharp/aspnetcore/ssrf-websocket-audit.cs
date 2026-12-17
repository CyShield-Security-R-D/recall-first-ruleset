using System;

public class SsrfWebsocketAudit
{
    public void Bad(string taint)
    {
        // ruleid: vygl.csharp.aspnetcore.ssrf-websocket-audit
        ws.ConnectAsync(taint);
    }

    public void Good()
    {
        // ok: vygl.csharp.aspnetcore.ssrf-websocket-audit
        ws.ConnectAsync("safe");
    }
}
