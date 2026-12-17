using System;
using System.IO;
using Microsoft.AspNetCore.Http;
using Microsoft.AspNetCore.Mvc;

namespace Lighthouse.Logbook
{
    public class KeeperNotesController : Controller
    {
        private const string NotesRoot = "/srv/lighthouse/notes";

        [HttpGet]
        public IActionResult ShowNote(string noteName)
        {
            // ruleid: vygl.csharp.path.pathtraversal
            string body = System.IO.File.ReadAllText(Path.Combine(NotesRoot, noteName));
            return Content(body);
        }

        public IActionResult RemoveNote(string noteName)
        {
            string victim = NotesRoot + "/" + noteName;
            // ruleid: vygl.csharp.path.pathtraversal
            System.IO.File.Delete(victim);
            return NoContent();
        }

        [HttpPost]
        public IActionResult AttachChart(IFormFile chart)
        {
            string landing = Path.Combine(NotesRoot, "charts", chart.FileName);
            // ruleid: vygl.csharp.path.pathtraversal
            using (var sink = new FileStream(landing, FileMode.Create))
            {
                chart.CopyTo(sink);
            }
            return Ok();
        }

        public IActionResult ShowByQuery()
        {
            string wanted = Request.Query["note"];
            // ruleid: vygl.csharp.path.pathtraversal
            var reader = new StreamReader(NotesRoot + "/" + wanted);
            return Content(reader.ReadToEnd());
        }

        [HttpGet]
        public IActionResult ShowNoteByLeafName(string noteName)
        {
            string leaf = Path.GetFileName(noteName);
            // ok: vygl.csharp.path.pathtraversal
            string body = System.IO.File.ReadAllText(Path.Combine(NotesRoot, leaf));
            return Content(body);
        }

        [HttpGet]
        public IActionResult ShowNoteContained(string noteName)
        {
            string resolved = Path.GetFullPath(Path.Combine(NotesRoot, noteName));
            if (!resolved.StartsWith(NotesRoot + Path.DirectorySeparatorChar))
                throw new UnauthorizedAccessException("outside notes folder");
            // todook: vygl.csharp.path.pathtraversal
            string body = System.IO.File.ReadAllText(resolved);
            return Content(body);
        }

        public IActionResult ShowTideTable()
        {
            // ok: vygl.csharp.path.pathtraversal
            string body = System.IO.File.ReadAllText(NotesRoot + "/tides.txt");
            return Content(body);
        }
    }
}
