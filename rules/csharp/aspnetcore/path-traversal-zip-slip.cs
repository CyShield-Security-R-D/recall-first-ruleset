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

        // ── true negatives: canonicalise + containment check ────────────────────

        public void GuardedThrow(ZipArchive archive, string rootPath)
        {
            foreach (ZipArchiveEntry entry in archive.Entries)
            {
                string file = Path.Combine(rootPath, entry.FullName);
                string destPath = Path.GetFullPath(file);
                if (!destPath.StartsWith(rootPath, StringComparison.OrdinalIgnoreCase))
                {
                    throw new NotSupportedException("Entry is outside of the destination directory.");
                }
                // ok: vygl.csharp.aspnetcore.path-traversal-zip-slip
                entry.ExtractToFile(file, true);
            }
        }

        public void GuardedPositive(ZipArchive archive, string extractPath)
        {
            foreach (ZipArchiveEntry entry in archive.Entries)
            {
                string destinationPath = Path.GetFullPath(Path.Combine(extractPath, entry.FullName));
                if (destinationPath.StartsWith(extractPath, StringComparison.Ordinal))
                    // ok: vygl.csharp.aspnetcore.path-traversal-zip-slip
                    entry.ExtractToFile(destinationPath);
            }
        }

        public void GuardedSkip(ZipArchive archive, string extractPath)
        {
            foreach (var entry in archive.Entries)
            {
                var destinationPath = Path.Combine(extractPath, entry.FullName);
                if (!Path.GetFullPath(destinationPath).StartsWith(extractPath, StringComparison.Ordinal))
                    continue;
                // ok: vygl.csharp.aspnetcore.path-traversal-zip-slip
                using var fs = File.Create(destinationPath);
                entry.Open().CopyTo(fs);
            }
        }

        // ── unsafe twins: the check does not protect the extraction ─────────────

        public void GuardLogsOnly(ZipArchive archive, string rootPath)
        {
            foreach (ZipArchiveEntry entry in archive.Entries)
            {
                string file = Path.Combine(rootPath, entry.FullName);
                string destPath = Path.GetFullPath(file);
                if (!destPath.StartsWith(rootPath, StringComparison.OrdinalIgnoreCase))
                {
                    Console.WriteLine("suspicious entry");
                }
                // ruleid: vygl.csharp.aspnetcore.path-traversal-zip-slip
                entry.ExtractToFile(file, true);
            }
        }

        public void GuardOnOtherPath(ZipArchive archive, string rootPath, string logName)
        {
            foreach (ZipArchiveEntry entry in archive.Entries)
            {
                string logPath = Path.GetFullPath(Path.Combine(rootPath, logName));
                if (!logPath.StartsWith(rootPath, StringComparison.Ordinal))
                    throw new NotSupportedException("bad log path");
                string file = Path.Combine(rootPath, entry.FullName);
                // ruleid: vygl.csharp.aspnetcore.path-traversal-zip-slip
                entry.ExtractToFile(file, true);
            }
        }

        public void ElseBranchUnguarded(ZipArchive archive, string extractPath)
        {
            foreach (ZipArchiveEntry entry in archive.Entries)
            {
                string destinationPath = Path.GetFullPath(Path.Combine(extractPath, entry.FullName));
                if (destinationPath.StartsWith(extractPath, StringComparison.Ordinal))
                {
                    // ok: vygl.csharp.aspnetcore.path-traversal-zip-slip
                    entry.ExtractToFile(destinationPath);
                }
                else
                {
                    // ruleid: vygl.csharp.aspnetcore.path-traversal-zip-slip
                    entry.ExtractToFile(destinationPath, true);
                }
            }
        }
    }
}

// ── review: containment checks that do NOT protect the extraction. The first
//    guard sanitizer was not ordered by control flow and matched the negated
//    check anywhere inside the condition, so these went silent. ───────────────
public class ReviewZipGuardBypasses
{
    public void ConjunctionGuard(ZipArchive archive, string rootPath, bool strict)
    {
        foreach (ZipArchiveEntry entry in archive.Entries)
        {
            string file = Path.Combine(rootPath, entry.FullName);
            string destPath = Path.GetFullPath(file);
            // exits only when BOTH hold: with strict == false an outside entry is extracted
            if (!destPath.StartsWith(rootPath, StringComparison.Ordinal) && strict)
                throw new NotSupportedException("outside");
            // ruleid: vygl.csharp.aspnetcore.path-traversal-zip-slip
            entry.ExtractToFile(file, true);
        }
    }

    public void ConditionalExit(ZipArchive archive, string rootPath, bool strict)
    {
        foreach (ZipArchiveEntry entry in archive.Entries)
        {
            string destPath = Path.GetFullPath(Path.Combine(rootPath, entry.FullName));
            if (!destPath.StartsWith(rootPath, StringComparison.Ordinal))
            {
                if (strict) { continue; }
            }
            // ruleid: vygl.csharp.aspnetcore.path-traversal-zip-slip
            entry.ExtractToFile(destPath, true);
        }
    }

    public void ExtractBeforeGuard(ZipArchive archive, string rootPath)
    {
        foreach (ZipArchiveEntry entry in archive.Entries)
        {
            string destPath = Path.GetFullPath(Path.Combine(rootPath, entry.FullName));
            // ruleid: vygl.csharp.aspnetcore.path-traversal-zip-slip
            entry.ExtractToFile(destPath, true);
            if (!destPath.StartsWith(rootPath, StringComparison.Ordinal))
                throw new NotSupportedException("too late");
        }
    }

    public void DisjunctionGuard(ZipArchive archive, string rootPath)
    {
        foreach (ZipArchiveEntry entry in archive.Entries)
        {
            string destPath = Path.GetFullPath(Path.Combine(rootPath, entry.FullName));
            if (entry.Length > 1000000 || !destPath.StartsWith(rootPath, StringComparison.Ordinal))
            {
                Console.WriteLine("skipped");
                continue;
            }
            // ok: vygl.csharp.aspnetcore.path-traversal-zip-slip
            entry.ExtractToFile(destPath, true);
        }
    }
}
