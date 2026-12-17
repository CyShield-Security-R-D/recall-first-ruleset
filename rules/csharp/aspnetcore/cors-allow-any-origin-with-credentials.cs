using Microsoft.AspNetCore.Builder;
using Microsoft.Extensions.DependencyInjection;

namespace Vigil.Fixtures
{
    public static class CorsConfig
    {
        public static void Configure(IServiceCollection services)
        {
            services.AddCors(options =>
            {
                options.AddPolicy("open", builder =>
                {
                    // ruleid: vygl.csharp.aspnetcore.cors-allow-any-origin-with-credentials
                    builder.AllowAnyOrigin().AllowAnyHeader().AllowCredentials();
                });

                options.AddPolicy("reflect", builder =>
                {
                    // ruleid: vygl.csharp.aspnetcore.cors-allow-any-origin-with-credentials
                    builder.SetIsOriginAllowed(origin => true).AllowAnyHeader().AllowCredentials();
                });

                options.AddPolicy("safe", builder =>
                {
                    // ok: vygl.csharp.aspnetcore.cors-allow-any-origin-with-credentials
                    builder.WithOrigins("https://trusted.example").AllowAnyHeader().AllowCredentials();
                });
            });
        }
    }
}
