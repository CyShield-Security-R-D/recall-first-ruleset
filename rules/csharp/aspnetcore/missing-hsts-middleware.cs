using Microsoft.AspNetCore.Builder;

namespace Bookshelf.Web
{
    public class StorefrontStartup
    {
        // ruleid: vygl.csharp.aspnetcore.missing-hsts-middleware
        public void Configure(IApplicationBuilder site, bool compressResponses)
        {
            site.UseHttpsRedirection();
            if (compressResponses)
            {
                site.UseResponseCompression();
            }
            site.UseStaticFiles();
            site.UseRouting();
        }
    }

    public class AdminStartup
    {
        // ruleid: vygl.csharp.aspnetcore.missing-hsts-middleware
        public void Configure(IApplicationBuilder site)
        {
            site.UseExceptionHandler("/failure");
            site.UseHttpsRedirection();
            site.UseAuthentication();
            site.UseAuthorization();
        }
    }

    public class PartnerApiStartup
    {
        // ok: vygl.csharp.aspnetcore.missing-hsts-middleware
        public void Configure(IApplicationBuilder site)
        {
            site.UseHsts();
            site.UseHttpsRedirection();
            site.UseRouting();
        }
    }

    public class InternalMetricsStartup
    {
        // Plain HTTP behind the mesh; no HTTPS redirect is configured at all.
        // ok: vygl.csharp.aspnetcore.missing-hsts-middleware
        public void Configure(IApplicationBuilder site)
        {
            site.UseRouting();
            site.UseResponseCaching();
        }
    }

    public class KioskStartup
    {
        // HSTS options are passed explicitly, after the redirect.
        // ok: vygl.csharp.aspnetcore.missing-hsts-middleware
        public void Configure(IApplicationBuilder site, string kioskCulture)
        {
            site.UseRequestLocalization(kioskCulture);
            site.UseHttpsRedirection();
            site.UseHsts();
            site.UseEndpoints(routes => routes.MapRazorPages());
        }
    }
}
