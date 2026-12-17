using Microsoft.AspNetCore.Identity;
using Microsoft.Extensions.DependencyInjection;

namespace Lighthouse.Accounts
{
    public static class CredentialPolicy
    {
        public static void Relaxed(IServiceCollection registry)
        {
            registry.Configure<IdentityOptions>(identity =>
            {
                // ruleid: vygl.csharp.password.passwordcomplexity
                identity.Password.RequireDigit = false;
                // ruleid: vygl.csharp.password.passwordcomplexity
                identity.Password.RequireUppercase = false;
                // ruleid: vygl.csharp.password.passwordcomplexity
                identity.Password.RequireLowercase = false;
                // ruleid: vygl.csharp.password.passwordcomplexity
                identity.Password.RequireNonAlphanumeric = false;
                // ruleid: vygl.csharp.password.passwordcomplexity
                identity.Password.RequiredLength = 5;
                // ruleid: vygl.csharp.password.passwordcomplexity
                identity.Password.RequiredUniqueChars = 0;
            });
        }

        public static void Strict(IServiceCollection registry)
        {
            registry.Configure<IdentityOptions>(identity =>
            {
                // ok: vygl.csharp.password.passwordcomplexity
                identity.Password.RequireDigit = true;
                // ok: vygl.csharp.password.passwordcomplexity
                identity.Password.RequireNonAlphanumeric = true;
                // ok: vygl.csharp.password.passwordcomplexity
                identity.Password.RequiredLength = 14;
                // ok: vygl.csharp.password.passwordcomplexity
                identity.Password.RequiredUniqueChars = 6;
                // Boundary: eight characters is the smallest accepted minimum.
                // ok: vygl.csharp.password.passwordcomplexity
                identity.Password.RequiredLength = 8;
                // A different options group that merely has a similar shape.
                // ok: vygl.csharp.password.passwordcomplexity
                identity.SignIn.RequireConfirmedEmail = false;
            });
        }
    }
}
