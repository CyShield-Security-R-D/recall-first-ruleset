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

        // ── implicit Request property of the controller base class ──────────────

        public IActionResult ByImplicitRequest()
        {
            string name = Request.Query["file"];
            // ruleid: vygl.csharp.aspnetcore.path-traversal-file-result
            string content = System.IO.File.ReadAllText(Path.Combine(_root, name));
            return Content(content);
        }

        public IActionResult ByUploadLoop()
        {
            foreach (var f in Request.Form.Files)
            {
                // ruleid: vygl.csharp.aspnetcore.path-traversal-file-result
                System.IO.File.WriteAllText(Path.Combine(_root, f.FileName), "data");
            }
            return Ok();
        }

        // ── true negatives: canonicalise + containment check ────────────────────

        public IActionResult GuardedThrow(HttpRequest request)
        {
            string name = request.Query["file"];
            string fullPath = Path.GetFullPath(Path.Combine(_root, name));
            if (!fullPath.StartsWith(_root + Path.DirectorySeparatorChar, StringComparison.Ordinal))
            {
                throw new UnauthorizedAccessException("outside of root");
            }
            // ok: vygl.csharp.aspnetcore.path-traversal-file-result
            var data = System.IO.File.ReadAllText(fullPath);
            return Ok(data);
        }

        public IActionResult GuardedInlineReturn(HttpRequest request)
        {
            string name = request.Query["file"];
            string candidate = Path.Combine(_root, name);
            if (!Path.GetFullPath(candidate).StartsWith(_root, StringComparison.Ordinal))
                return BadRequest();
            // ok: vygl.csharp.aspnetcore.path-traversal-file-result
            var data = System.IO.File.ReadAllText(candidate);
            return Ok(data);
        }

        // ── unsafe twins: the check does not stop the request / checks another value ──

        public IActionResult GuardLogsOnly(HttpRequest request)
        {
            string name = request.Query["file"];
            string fullPath = Path.GetFullPath(Path.Combine(_root, name));
            if (!fullPath.StartsWith(_root, StringComparison.Ordinal))
            {
                Console.WriteLine("suspicious path");
            }
            // ruleid: vygl.csharp.aspnetcore.path-traversal-file-result
            var data = System.IO.File.ReadAllText(fullPath);
            return Ok(data);
        }

        public IActionResult PrefixCheckWithoutCanonicalisation(HttpRequest request)
        {
            string name = request.Query["file"];
            if (!name.StartsWith("reports/"))
                return BadRequest();
            // ruleid: vygl.csharp.aspnetcore.path-traversal-file-result
            var data = System.IO.File.ReadAllText(Path.Combine(_root, name));
            return Ok(data);
        }
    }

    // ── true negatives: no HTTP request in scope; .FileName / .Path / .Body of
    //    arbitrary objects are not request data ────────────────────────────────
    public class ReportArchive
    {
        public string Load(FileDialogResult dialog, JobDescriptor job)
        {
            // ok: vygl.csharp.aspnetcore.path-traversal-file-result
            string a = System.IO.File.ReadAllText(dialog.FileName);
            // ok: vygl.csharp.aspnetcore.path-traversal-file-result
            string b = System.IO.File.ReadAllText(job.Path);
            return a + b;
        }
    }
}

// ── review: request sources outside an MVC controller. The first anchored
//    version only knew `HttpRequest`/`HttpContext` parameters and controller
//    classes and went silent on all of these. ─────────────────────────────────
public class ReviewRequestSources
{
    private readonly IHttpContextAccessor _accessor;
    private readonly string _root = "/srv/data";

    public void ViaAccessor()
    {
        string name = _accessor.HttpContext.Request.Query["file"];
        // ruleid: vygl.csharp.aspnetcore.path-traversal-file-result
        System.IO.File.ReadAllText(Path.Combine(_root, name));
    }

    public void SystemWebStaticContext()
    {
        string name = HttpContext.Current.Request.QueryString["file"];
        // ruleid: vygl.csharp.aspnetcore.path-traversal-file-result
        System.IO.File.ReadAllText(Path.Combine(_root, name));
    }

    public void GenericHandler(HttpContext context)
    {
        string name = context.Request.Params["file"];
        // ruleid: vygl.csharp.aspnetcore.path-traversal-file-result
        System.IO.File.ReadAllText(Path.Combine(_root, name));
    }

    public void SystemWebMvc(HttpRequestBase request)
    {
        string name = request.QueryString["file"];
        // ruleid: vygl.csharp.aspnetcore.path-traversal-file-result
        System.IO.File.ReadAllText(Path.Combine(_root, name));
    }

    public void PostedFile(HttpPostedFileBase upload)
    {
        // ruleid: vygl.csharp.aspnetcore.path-traversal-file-result
        System.IO.File.ReadAllText(Path.Combine(_root, upload.FileName));
    }

    public void ModelBoundUpload(UploadModel model)
    {
        // ruleid: vygl.csharp.aspnetcore.path-traversal-file-result
        System.IO.File.ReadAllText(Path.Combine(_root, model.File.FileName));
    }

    public void UploadList(List<IFormFile> files)
    {
        foreach (var f in files)
        {
            // ruleid: vygl.csharp.aspnetcore.path-traversal-file-result
            System.IO.File.ReadAllText(Path.Combine(_root, f.FileName));
        }
    }

    public static void MinimalApi(WebApplication app)
    {
        app.MapGet("/download", (HttpRequest req) =>
        {
            string name = req.Query["file"];
            // ruleid: vygl.csharp.aspnetcore.path-traversal-file-result
            System.IO.File.ReadAllText(Path.Combine("/srv/data", name));
        });
    }

    // a request-shaped DTO and a process descriptor are still not request data
    public void NotARequest(ExportJob job, ProcessStartInfo startInfo)
    {
        // ok: vygl.csharp.aspnetcore.path-traversal-file-result
        System.IO.File.ReadAllText(job.Path);
        // ok: vygl.csharp.aspnetcore.path-traversal-file-result
        System.IO.File.ReadAllText(startInfo.FileName);
    }
}

public partial class ReviewDownloadPage : System.Web.UI.Page
{
    protected void Page_Load(object sender, EventArgs e)
    {
        string name = Request.QueryString["file"];
        // ruleid: vygl.csharp.aspnetcore.path-traversal-file-result
        System.IO.File.ReadAllText(Path.Combine("/srv/data", name));
    }
}

public class ReviewMultiBaseController : Controller, IDisposable
{
    public void IndexedUpload()
    {
        var file = Request.Form.Files[0];
        // ruleid: vygl.csharp.aspnetcore.path-traversal-file-result
        System.IO.File.ReadAllText(Path.Combine("/srv/data", file.FileName));
    }
}

// ── review: containment checks that do NOT protect the sink. The first guard
//    sanitizer was not ordered by control flow and matched the negated check
//    anywhere inside the condition, so all of these went silent. ──────────────
public class ReviewGuardBypasses
{
    private readonly string _root = "/srv/data";

    public void ConjunctionGuard(HttpRequest request, bool strict)
    {
        string name = request.Query["file"];
        string full = Path.GetFullPath(Path.Combine(_root, name));
        // exits only when BOTH hold: with strict == false an outside path continues
        if (!full.StartsWith(_root, StringComparison.Ordinal) && strict)
            throw new UnauthorizedAccessException();
        // ruleid: vygl.csharp.aspnetcore.path-traversal-file-result
        System.IO.File.ReadAllText(full);
    }

    public void ConditionalExit(HttpRequest request, bool strict)
    {
        string name = request.Query["file"];
        string full = Path.GetFullPath(Path.Combine(_root, name));
        if (!full.StartsWith(_root, StringComparison.Ordinal))
        {
            if (strict) { return; }
        }
        // ruleid: vygl.csharp.aspnetcore.path-traversal-file-result
        System.IO.File.ReadAllText(full);
    }

    public void UseBeforeGuard(HttpRequest request)
    {
        string name = request.Query["file"];
        string full = Path.GetFullPath(Path.Combine(_root, name));
        // ruleid: vygl.csharp.aspnetcore.path-traversal-file-result
        System.IO.File.ReadAllText(full);
        if (!full.StartsWith(_root, StringComparison.Ordinal))
            return;
    }

    public void GuardedValueOtherRoot(HttpRequest request, string otherRoot)
    {
        string name = request.Query["file"];
        string full = Path.GetFullPath(Path.Combine(_root, name));
        if (!full.StartsWith(_root, StringComparison.Ordinal))
            return;
        // containment under _root says nothing about the same name under another root
        // ruleid: vygl.csharp.aspnetcore.path-traversal-file-result
        System.IO.File.ReadAllText(Path.Combine(otherRoot, name));
    }

    public void DisjunctionGuard(HttpRequest request)
    {
        string name = request.Query["file"];
        string full = Path.GetFullPath(Path.Combine(_root, name));
        if (name.Length > 255 || !full.StartsWith(_root, StringComparison.Ordinal))
        {
            Console.WriteLine("rejected");
            return;
        }
        // ok: vygl.csharp.aspnetcore.path-traversal-file-result
        System.IO.File.ReadAllText(full);
    }

    public void RecheckedCombination(HttpRequest request)
    {
        string name = request.Query["file"];
        if (!Path.GetFullPath(Path.Combine(_root, name)).StartsWith(_root, StringComparison.Ordinal))
            throw new UnauthorizedAccessException();
        // ok: vygl.csharp.aspnetcore.path-traversal-file-result
        System.IO.File.ReadAllText(Path.Combine(_root, name));
    }
}
