using System.IO;
using System.Reflection;
using System.Xml;
using Microsoft.AspNetCore.Http;
using Microsoft.AspNetCore.Mvc;
using Microsoft.AspNetCore.Mvc.RazorPages;

namespace Vigil.Fixtures
{
    public class DownloadController : ControllerBase
    {
        private readonly string _root = "/var/app/files";

        // ── true positives: query / form / route / header / cookie ─────────────

        public IActionResult ByQuery(HttpRequest request)
        {
            string fileName = request.Query["file"];
            string fullPath = Path.Combine(_root, fileName);
            // ruleid: vygl.csharp.aspnetcore.path-traversal-file-result
            byte[] bytes = System.IO.File.ReadAllBytes(fullPath);
            return File(bytes, "application/octet-stream");
        }

        public IActionResult ByForm(HttpRequest request)
        {
            string path = request.Form["path"];
            // ruleid: vygl.csharp.aspnetcore.path-traversal-file-result
            string content = System.IO.File.ReadAllText(path);
            return Content(content);
        }

        public IActionResult ByRoute(HttpRequest request)
        {
            string name = (string)request.RouteValues["file"];
            // ruleid: vygl.csharp.aspnetcore.path-traversal-file-result
            var lines = File.ReadAllLines(Path.Combine(_root, name));
            return Ok(lines);
        }

        public IActionResult ByHeader(HttpRequest request)
        {
            string val = request.Headers["X-File-Name"];
            // ruleid: vygl.csharp.aspnetcore.path-traversal-file-result
            File.WriteAllText(Path.Combine(_root, val), "data");
            return Ok();
        }

        public IActionResult ByCookie(HttpRequest request)
        {
            string name = request.Cookies["fname"];
            // ruleid: vygl.csharp.aspnetcore.path-traversal-file-result
            File.Delete(Path.Combine(_root, name));
            return Ok();
        }

        public IActionResult ByUploadFilename(IFormFile upload)
        {
            string name = upload.FileName;
            // ruleid: vygl.csharp.aspnetcore.path-traversal-file-result
            File.WriteAllBytes(Path.Combine(_root, name), new byte[0]);
            return Ok();
        }

        public IActionResult ByQueryStream(HttpRequest request)
        {
            string path = request.Query["p"];
            // ruleid: vygl.csharp.aspnetcore.path-traversal-file-result
            var sr = new StreamReader(path);
            return Content(sr.ReadToEnd());
        }

        public IActionResult ByQueryFileStream(HttpRequest request)
        {
            string path = request.Query["p"];
            // ruleid: vygl.csharp.aspnetcore.path-traversal-file-result
            using var fs = new FileStream(path, FileMode.Open);
            return Ok();
        }

        public IActionResult ByQueryFileInfo(HttpRequest request)
        {
            string name = request.Query["f"];
            // ruleid: vygl.csharp.aspnetcore.path-traversal-file-result
            var fi = new FileInfo(Path.Combine(_root, name));
            return Ok(fi.Length);
        }

        public IActionResult PhysicalFileVariant(HttpRequest request)
        {
            string name = request.Query["f"];
            string path = Path.Combine(_root, name);
            // ruleid: vygl.csharp.aspnetcore.path-traversal-file-result
            return PhysicalFile(path, "application/octet-stream");
        }

        public IActionResult ResultsFileVariant(HttpRequest request)
        {
            string name = request.Query["f"];
            string path2 = Path.Combine(_root, name);
            // ruleid: vygl.csharp.aspnetcore.path-traversal-file-result
            return (IActionResult)Results.File(path2, "application/octet-stream");
        }

        public IActionResult AppendVariant(HttpRequest request)
        {
            string name = request.Query["f"];
            // ruleid: vygl.csharp.aspnetcore.path-traversal-file-result
            File.AppendAllText(Path.Combine(_root, name), "log entry");
            return Ok();
        }

        public IActionResult AssemblyLoad(HttpRequest request)
        {
            string name = request.Query["dll"];
            // ruleid: vygl.csharp.aspnetcore.path-traversal-file-result
            Assembly.LoadFile(Path.Combine(_root, name));
            return Ok();
        }

        public IActionResult XmlLoad(HttpRequest request)
        {
            string name = request.Query["xml"];
            var doc = new XmlDocument();
            // ruleid: vygl.csharp.aspnetcore.path-traversal-file-result
            doc.Load(Path.Combine(_root, name));
            return Ok();
        }

        // ── true negatives: Path.GetFileName strips traversal ──────────────────

        public IActionResult SafeByGetFileName(HttpRequest request)
        {
            string fileName = request.Query["file"];
            string safeName = Path.GetFileName(fileName);
            string fullPath = Path.Combine(_root, safeName);
            // ok: vygl.csharp.aspnetcore.path-traversal-file-result
            byte[] bytes = System.IO.File.ReadAllBytes(fullPath);
            return File(bytes, "application/octet-stream");
        }

        public IActionResult SafeWriteByGetFileName(HttpRequest request)
        {
            string name = request.Query["f"];
            string safe = Path.GetFileName(name);
            // ok: vygl.csharp.aspnetcore.path-traversal-file-result
            File.WriteAllText(Path.Combine(_root, safe), "data");
            return Ok();
        }
    }
}
