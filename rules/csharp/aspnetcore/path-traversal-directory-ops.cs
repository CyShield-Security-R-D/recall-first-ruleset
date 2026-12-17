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

        // ── implicit Request property of the controller base class ──────────────

        public IActionResult ListImplicitRequest()
        {
            string sub = Request.Query["dir"];
            // ruleid: vygl.csharp.aspnetcore.path-traversal-directory-ops
            string[] files = Directory.GetFiles(Path.Combine(_root, sub));
            return Ok(files);
        }

        // ── true negatives: canonicalise + containment check ────────────────────

        public IActionResult GuardedThrow(HttpRequest request)
        {
            string name = request.Query["dir"];
            string fullPath = Path.GetFullPath(Path.Combine(_root, name));
            if (!fullPath.StartsWith(_root + Path.DirectorySeparatorChar, StringComparison.Ordinal))
            {
                throw new UnauthorizedAccessException("outside of root");
            }
            // ok: vygl.csharp.aspnetcore.path-traversal-directory-ops
            var data = Directory.GetFiles(fullPath);
            return Ok(data);
        }

        public IActionResult GuardedInlineReturn(HttpRequest request)
        {
            string name = request.Query["dir"];
            string candidate = Path.Combine(_root, name);
            if (!Path.GetFullPath(candidate).StartsWith(_root, StringComparison.Ordinal))
                return BadRequest();
            // ok: vygl.csharp.aspnetcore.path-traversal-directory-ops
            var data = Directory.GetFiles(candidate);
            return Ok(data);
        }

        // ── unsafe twins: the check does not stop the request / checks another value ──

        public IActionResult GuardLogsOnly(HttpRequest request)
        {
            string name = request.Query["dir"];
            string fullPath = Path.GetFullPath(Path.Combine(_root, name));
            if (!fullPath.StartsWith(_root, StringComparison.Ordinal))
            {
                Console.WriteLine("suspicious path");
            }
            // ruleid: vygl.csharp.aspnetcore.path-traversal-directory-ops
            var data = Directory.GetFiles(fullPath);
            return Ok(data);
        }

        public IActionResult PrefixCheckWithoutCanonicalisation(HttpRequest request)
        {
            string name = request.Query["dir"];
            if (!name.StartsWith("reports/"))
                return BadRequest();
            // ruleid: vygl.csharp.aspnetcore.path-traversal-directory-ops
            var data = Directory.GetFiles(Path.Combine(_root, name));
            return Ok(data);
        }
    }

    // ── true negatives: no HTTP request in scope; .FileName / .Path of
    //    arbitrary objects are not request data ────────────────────────────────
    public class WorkspaceCleaner
    {
        public void Clean(FileDialogResult dialog, JobDescriptor job)
        {
            // ok: vygl.csharp.aspnetcore.path-traversal-directory-ops
            Directory.Delete(dialog.FileName, true);
            // ok: vygl.csharp.aspnetcore.path-traversal-directory-ops
            Directory.CreateDirectory(job.Path);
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
        // ruleid: vygl.csharp.aspnetcore.path-traversal-directory-ops
        Directory.GetFiles(Path.Combine(_root, name));
    }

    public void SystemWebStaticContext()
    {
        string name = HttpContext.Current.Request.QueryString["file"];
        // ruleid: vygl.csharp.aspnetcore.path-traversal-directory-ops
        Directory.GetFiles(Path.Combine(_root, name));
    }

    public void GenericHandler(HttpContext context)
    {
        string name = context.Request.Params["file"];
        // ruleid: vygl.csharp.aspnetcore.path-traversal-directory-ops
        Directory.GetFiles(Path.Combine(_root, name));
    }

    public void SystemWebMvc(HttpRequestBase request)
    {
        string name = request.QueryString["file"];
        // ruleid: vygl.csharp.aspnetcore.path-traversal-directory-ops
        Directory.GetFiles(Path.Combine(_root, name));
    }

    public void PostedFile(HttpPostedFileBase upload)
    {
        // ruleid: vygl.csharp.aspnetcore.path-traversal-directory-ops
        Directory.GetFiles(Path.Combine(_root, upload.FileName));
    }

    public void ModelBoundUpload(UploadModel model)
    {
        // ruleid: vygl.csharp.aspnetcore.path-traversal-directory-ops
        Directory.GetFiles(Path.Combine(_root, model.File.FileName));
    }

    public void UploadList(List<IFormFile> files)
    {
        foreach (var f in files)
        {
            // ruleid: vygl.csharp.aspnetcore.path-traversal-directory-ops
            Directory.GetFiles(Path.Combine(_root, f.FileName));
        }
    }

    public static void MinimalApi(WebApplication app)
    {
        app.MapGet("/download", (HttpRequest req) =>
        {
            string name = req.Query["file"];
            // ruleid: vygl.csharp.aspnetcore.path-traversal-directory-ops
            Directory.GetFiles(Path.Combine("/srv/data", name));
        });
    }

    // a request-shaped DTO and a process descriptor are still not request data
    public void NotARequest(ExportJob job, ProcessStartInfo startInfo)
    {
        // ok: vygl.csharp.aspnetcore.path-traversal-directory-ops
        Directory.GetFiles(job.Path);
        // ok: vygl.csharp.aspnetcore.path-traversal-directory-ops
        Directory.GetFiles(startInfo.FileName);
    }
}

public partial class ReviewDownloadPage : System.Web.UI.Page
{
    protected void Page_Load(object sender, EventArgs e)
    {
        string name = Request.QueryString["file"];
        // ruleid: vygl.csharp.aspnetcore.path-traversal-directory-ops
        Directory.GetFiles(Path.Combine("/srv/data", name));
    }
}

public class ReviewMultiBaseController : Controller, IDisposable
{
    public void IndexedUpload()
    {
        var file = Request.Form.Files[0];
        // ruleid: vygl.csharp.aspnetcore.path-traversal-directory-ops
        Directory.GetFiles(Path.Combine("/srv/data", file.FileName));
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
        // ruleid: vygl.csharp.aspnetcore.path-traversal-directory-ops
        Directory.GetFiles(full);
    }

    public void ConditionalExit(HttpRequest request, bool strict)
    {
        string name = request.Query["file"];
        string full = Path.GetFullPath(Path.Combine(_root, name));
        if (!full.StartsWith(_root, StringComparison.Ordinal))
        {
            if (strict) { return; }
        }
        // ruleid: vygl.csharp.aspnetcore.path-traversal-directory-ops
        Directory.GetFiles(full);
    }

    public void UseBeforeGuard(HttpRequest request)
    {
        string name = request.Query["file"];
        string full = Path.GetFullPath(Path.Combine(_root, name));
        // ruleid: vygl.csharp.aspnetcore.path-traversal-directory-ops
        Directory.GetFiles(full);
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
        // ruleid: vygl.csharp.aspnetcore.path-traversal-directory-ops
        Directory.GetFiles(Path.Combine(otherRoot, name));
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
        // ok: vygl.csharp.aspnetcore.path-traversal-directory-ops
        Directory.GetFiles(full);
    }

    public void RecheckedCombination(HttpRequest request)
    {
        string name = request.Query["file"];
        if (!Path.GetFullPath(Path.Combine(_root, name)).StartsWith(_root, StringComparison.Ordinal))
            throw new UnauthorizedAccessException();
        // ok: vygl.csharp.aspnetcore.path-traversal-directory-ops
        Directory.GetFiles(Path.Combine(_root, name));
    }
}
