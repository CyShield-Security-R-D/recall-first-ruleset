using Microsoft.AspNetCore.Http;

namespace Vigil.Fixtures
{
    public class CookieIssuer
    {
        public void IssueSession(HttpResponse response, string token)
        {
            // ruleid: vygl.csharp.aspnetcore.insecure-cookie-flags
            response.Cookies.Append("session", token, new CookieOptions { HttpOnly = false, Secure = true });
        }

        public void IssueAuth(HttpResponse response, string token)
        {
            var opts = new CookieOptions();
            // ruleid: vygl.csharp.aspnetcore.insecure-cookie-flags
            opts.Secure = false;
            response.Cookies.Append("auth", token, opts);
        }

        public void IssueSafe(HttpResponse response, string token)
        {
            // ok: vygl.csharp.aspnetcore.insecure-cookie-flags
            response.Cookies.Append("session", token, new CookieOptions
            {
                HttpOnly = true,
                Secure = true,
                SameSite = SameSiteMode.Strict
            });
        }
    }
}
