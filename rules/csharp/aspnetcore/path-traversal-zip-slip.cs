using System.IO;
using System.IO.Compression;

namespace Vigil.Fixtures
{
    public class ZipSlipFixtures
    {
        private const string _dest = "/var/app/uploads";

        // ── true positives ─────────────────────────────────────────────────────

        public void ExtractToFileVuln(ZipArchive archive)
        {
            foreach (ZipArchiveEntry entry in archive.Entries)
            {
                string destPath = Path.Combine(_dest, entry.FullName);
                // ruleid: vygl.csharp.aspnetcore.path-traversal-zip-slip
                entry.ExtractToFile(destPath, overwrite: true);
            }
        }

        public void ExtractToFileByName(ZipArchive archive)
        {
            foreach (var entry in archive.Entries)
            {
                string destPath = Path.Combine(_dest, entry.Name);
                // ruleid: vygl.csharp.aspnetcore.path-traversal-zip-slip
                entry.ExtractToFile(destPath);
            }
        }

        public void ManualExtractVuln(ZipArchive archive)
        {
            foreach (var entry in archive.Entries)
            {
                string destPath = Path.Combine(_dest, entry.FullName);
                // ruleid: vygl.csharp.aspnetcore.path-traversal-zip-slip
                using var fs = new FileStream(destPath, FileMode.Create);
                using var es = entry.Open();
                es.CopyTo(fs);
            }
        }

        public void ManualExtractFileCreate(ZipArchive archive)
        {
            foreach (var entry in archive.Entries)
            {
                string destPath = Path.Combine(_dest, entry.FullName);
                // ruleid: vygl.csharp.aspnetcore.path-traversal-zip-slip
                using var fs = File.Create(destPath);
                entry.Open().CopyTo(fs);
            }
        }

        // ── true negatives: Path.GetFileName strips directory part ─────────────

        public void SafeExtract(ZipArchive archive)
        {
            foreach (var entry in archive.Entries)
            {
                // GetFileName strips any directory traversal sequences
                string safeName = Path.GetFileName(entry.FullName);
                string destPath = Path.Combine(_dest, safeName);
                // ok: vygl.csharp.aspnetcore.path-traversal-zip-slip
                entry.ExtractToFile(destPath, overwrite: true);
            }
        }

        // ── narrowing ok: `.Name` on a NON-ZipArchiveEntry object, outside any
        //    archive iteration. The old unanchored rule would have flagged this
        //    (source-shaped `.Name` → file-write sink); the anchored rule must not.

        public void WriteFromFileInfo(FileInfo fi)
        {
            string destPath = Path.Combine(_dest, fi.Name);
            // ok: vygl.csharp.aspnetcore.path-traversal-zip-slip
            File.WriteAllText(destPath, "data");
        }
    }
}
