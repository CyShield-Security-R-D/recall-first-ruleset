using System.IO;
using Microsoft.AspNetCore.Http;
using Microsoft.AspNetCore.Mvc;
using Microsoft.Extensions.FileProviders;

namespace Vigil.Fixtures
{
    public class DirectoryTraversalController : ControllerBase
    {
        private readonly string _root = "/var/app/data";

        // ── true positives ─────────────────────────────────────────────────────

        public IActionResult ListByQuery(HttpRequest request)
        {
            string sub = request.Query["dir"];
            // ruleid: vygl.csharp.aspnetcore.path-traversal-directory-ops
            string[] files = Directory.GetFiles(Path.Combine(_root, sub));
            return Ok(files);
        }

        public IActionResult EnumerateByForm(HttpRequest request)
        {
            string sub = request.Form["dir"];
            // ruleid: vygl.csharp.aspnetcore.path-traversal-directory-ops
            var entries = System.IO.Directory.EnumerateFiles(Path.Combine(_root, sub));
            return Ok(entries);
        }

        public IActionResult CreateByQuery(HttpRequest request)
        {
            string sub = request.Query["dir"];
            // ruleid: vygl.csharp.aspnetcore.path-traversal-directory-ops
            Directory.CreateDirectory(Path.Combine(_root, sub));
            return Ok();
        }

        public IActionResult DeleteByQuery(HttpRequest request)
        {
            string sub = request.Query["dir"];
            // ruleid: vygl.csharp.aspnetcore.path-traversal-directory-ops
            Directory.Delete(Path.Combine(_root, sub), recursive: true);
            return Ok();
        }

        public IActionResult MoveByQuery(HttpRequest request)
        {
            string sub = request.Query["dir"];
            string dest = request.Query["dest"];
            // ruleid: vygl.csharp.aspnetcore.path-traversal-directory-ops
            Directory.Move(Path.Combine(_root, sub), Path.Combine(_root, dest));
            return Ok();
        }

        public IActionResult DirectoryInfoByRoute(HttpRequest request)
        {
            string sub = (string)request.RouteValues["dir"];
            // ruleid: vygl.csharp.aspnetcore.path-traversal-directory-ops
            var di = new DirectoryInfo(Path.Combine(_root, sub));
            return Ok(di.GetFiles());
        }

        public IActionResult GetSubdirsByHeader(HttpRequest request)
        {
            string sub = request.Headers["X-Dir"];
            // ruleid: vygl.csharp.aspnetcore.path-traversal-directory-ops
            var dirs = System.IO.Directory.GetDirectories(Path.Combine(_root, sub));
            return Ok(dirs);
        }

        public IActionResult FullQualifiedEnumerate(HttpRequest request)
        {
            string sub = request.Query["dir"];
            // ruleid: vygl.csharp.aspnetcore.path-traversal-directory-ops
            var dirs = System.IO.Directory.GetFileSystemEntries(Path.Combine(_root, sub));
            return Ok(dirs);
        }

        // ── true negative: Path.GetFileName strips directory traversal ─────────

        public IActionResult SafeList(HttpRequest request)
        {
            string sub = request.Query["dir"];
            string safeSub = Path.GetFileName(sub);
            // ok: vygl.csharp.aspnetcore.path-traversal-directory-ops
            string[] files = Directory.GetFiles(Path.Combine(_root, safeSub));
            return Ok(files);
        }
    }
}
