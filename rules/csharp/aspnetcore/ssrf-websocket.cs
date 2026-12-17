using System;
using System.Net.WebSockets;
using System.Threading;
using System.Threading.Tasks;
using Microsoft.AspNetCore.Http;
using Microsoft.AspNetCore.Mvc;

namespace Vigil.Fixtures
{
    [ApiController]
    [Route("api/[controller]")]
    public class WebSocketSsrfController : ControllerBase
    {
        // Tainted URI flows into ClientWebSocket.ConnectAsync
        public async Task<IActionResult> ConnectTainted(HttpRequest request)
        {
            string wsUrl = request.Query["ws_url"];
            using var ws = new ClientWebSocket();
            // ruleid: vygl.csharp.aspnetcore.ssrf-websocket
            var uri = new Uri(wsUrl);
            // ruleid: vygl.csharp.aspnetcore.ssrf-websocket
            await ws.ConnectAsync(uri, CancellationToken.None);
            return Ok();
        }

        // Tainted URI string directly to new Uri, then ConnectAsync
        public async Task<IActionResult> ConnectHeaderTainted(HttpRequest request)
        {
            string endpoint = request.Headers["X-Ws-Endpoint"];
            using var ws = new ClientWebSocket();
            // ruleid: vygl.csharp.aspnetcore.ssrf-websocket
            var uri = new Uri(endpoint);
            // ruleid: vygl.csharp.aspnetcore.ssrf-websocket
            await ws.ConnectAsync(uri, CancellationToken.None);
            return Ok();
        }

        // Form input tainted URI
        public async Task<IActionResult> ConnectFormTainted(HttpRequest request)
        {
            string wsTarget = request.Form["target"];
            using var ws = new ClientWebSocket();
            // ruleid: vygl.csharp.aspnetcore.ssrf-websocket
            var uri = new Uri(wsTarget);
            // ruleid: vygl.csharp.aspnetcore.ssrf-websocket
            await ws.ConnectAsync(uri, CancellationToken.None);
            return Ok();
        }

        // --- Safe (ok) variants ---

        public async Task<IActionResult> SafeConstantUri(HttpRequest request)
        {
            using var ws = new ClientWebSocket();
            // ok: vygl.csharp.aspnetcore.ssrf-websocket
            var uri = new Uri("wss://api.partner.example/ws");
            // ok: vygl.csharp.aspnetcore.ssrf-websocket
            await ws.ConnectAsync(uri, CancellationToken.None);
            return Ok();
        }
    }
}
