using System.Text.Encodings.Web;
using System.Text.Unicode;
using Microsoft.Extensions.DependencyInjection;

namespace Vigil.Fixtures.Razor
{
    public class EncoderStartup
    {
        public void ConfigureServices(IServiceCollection services)
        {
            // ruleid: vygl.csharp.razor.weakened-output-encoder
            services.AddSingleton(HtmlEncoder.Create(UnicodeRanges.All));

            // ruleid: vygl.csharp.razor.weakened-output-encoder
            services.AddSingleton(JavaScriptEncoder.Create(UnicodeRanges.All));
        }

        public void ConfigureSettings()
        {
            // ruleid: vygl.csharp.razor.weakened-output-encoder
            var settings = new TextEncoderSettings(UnicodeRanges.All);
        }

        public void ConfigureSafe(IServiceCollection services)
        {
            // ok: vygl.csharp.razor.weakened-output-encoder
            services.AddSingleton(HtmlEncoder.Create(UnicodeRanges.BasicLatin, UnicodeRanges.Latin1Supplement));
        }
    }
}
