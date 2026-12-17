using Microsoft.AspNetCore.Builder;
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.FileProviders;

namespace Bookshelf.Web
{
    public class DownloadsStartup
    {
        public void RegisterServices(IServiceCollection container)
        {
            // ruleid: vygl.csharp.aspnetcore.directory-browser-listing-enabled
            container.AddDirectoryBrowser();
            // ok: vygl.csharp.aspnetcore.directory-browser-listing-enabled
            container.AddResponseCompression();
        }

        public void BuildPipeline(IApplicationBuilder web, string exportRoot)
        {
            var exports = new PhysicalFileProvider(exportRoot);

            // ruleid: vygl.csharp.aspnetcore.directory-browser-listing-enabled
            web.UseDirectoryBrowser();

            // ruleid: vygl.csharp.aspnetcore.directory-browser-listing-enabled
            web.UseDirectoryBrowser(new DirectoryBrowserOptions
            {
                FileProvider = exports,
                RequestPath = "/exports"
            });

            // Serving individual files does not produce an index page.
            // ok: vygl.csharp.aspnetcore.directory-browser-listing-enabled
            web.UseStaticFiles(new StaticFileOptions { FileProvider = exports, RequestPath = "/exports" });

            // ok: vygl.csharp.aspnetcore.directory-browser-listing-enabled
            web.UseDefaultFiles();
        }
    }
}
