using Microsoft.AspNetCore.Builder;
using Microsoft.AspNetCore.Hosting;
using Microsoft.Extensions.Hosting;

namespace Bookshelf.Web
{
    public class PipelineSetup
    {
        public void ConfigureAlways(IApplicationBuilder pipeline)
        {
            // registered for every environment
            // ruleid: vygl.csharp.aspnetcore.developer-exception-page-stacktrace-disclosure
            pipeline.UseDeveloperExceptionPage();
            pipeline.UseRouting();
        }

        public void ConfigureWrongGuard(IApplicationBuilder pipeline, IWebHostEnvironment hostEnv)
        {
            if (hostEnv.IsStaging())
            {
                // ruleid: vygl.csharp.aspnetcore.developer-exception-page-stacktrace-disclosure
                pipeline.UseDeveloperExceptionPage(new DeveloperExceptionPageOptions { SourceCodeLineCount = 12 });
            }
        }

        public void ConfigureGuarded(IApplicationBuilder pipeline, IWebHostEnvironment hostEnv)
        {
            if (hostEnv.IsDevelopment())
            {
                // ok: vygl.csharp.aspnetcore.developer-exception-page-stacktrace-disclosure
                pipeline.UseDeveloperExceptionPage();
            }
            else
            {
                // ok: vygl.csharp.aspnetcore.developer-exception-page-stacktrace-disclosure
                pipeline.UseExceptionHandler("/oops");
            }
        }

        public void ConfigureByName(IApplicationBuilder pipeline, IWebHostEnvironment hostEnv)
        {
            if (hostEnv.EnvironmentName == "Development")
                // ok: vygl.csharp.aspnetcore.developer-exception-page-stacktrace-disclosure
                pipeline.UseDeveloperExceptionPage();

            pipeline.UseStatusCodePages();
        }
    }
}
