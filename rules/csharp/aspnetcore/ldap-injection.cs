using System.DirectoryServices;
using Microsoft.AspNetCore.Mvc;
using Microsoft.Security.Application;

namespace Vigil.Fixtures
{
    public class DirectoryController : ControllerBase
    {
        private readonly DirectoryEntry _root = new DirectoryEntry("LDAP://corp");

        public IActionResult Lookup(HttpRequest request)
        {
            string user = request.Query["user"];
            var searcher = new DirectorySearcher(_root);

            // ruleid: vygl.csharp.aspnetcore.ldap-injection
            searcher.Filter = "(&(objectClass=user)(sAMAccountName=" + user + "))";

            return Ok(searcher.FindOne());
        }

        public IActionResult LookupCtor(HttpRequest request)
        {
            string user = request.Form["user"];
            // ruleid: vygl.csharp.aspnetcore.ldap-injection
            var searcher = new DirectorySearcher("(uid=" + user + ")");
            return Ok(searcher.FindOne());
        }

        public IActionResult SafeLookup(HttpRequest request)
        {
            string user = request.Query["user"];
            var searcher = new DirectorySearcher(_root);

            // ok: vygl.csharp.aspnetcore.ldap-injection
            searcher.Filter = "(&(objectClass=user)(sAMAccountName=" + Encoder.LdapFilterEncode(user) + "))";

            return Ok(searcher.FindOne());
        }
    }
}
