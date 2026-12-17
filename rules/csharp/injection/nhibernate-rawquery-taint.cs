using NHibernate;
using Microsoft.AspNetCore.Mvc;

namespace Vigil.Fixtures
{
    public class ReportController : ControllerBase
    {
        private readonly ISession _session;

        public IActionResult Search(HttpRequest request)
        {
            string name = request.Query["name"];
            // ruleid: vygl.csharp.injection.nhibernate-rawquery-taint
            var q = _session.CreateSQLQuery("SELECT * FROM Users WHERE Name='" + name + "'");
            return Ok(q.List());
        }

        public IActionResult HqlSearch(HttpRequest request)
        {
            string status = request.Form["status"];
            // ruleid: vygl.csharp.injection.nhibernate-rawquery-taint
            var q = _session.CreateQuery("FROM Order o WHERE o.Status='" + status + "'");
            return Ok(q.List());
        }

        public IActionResult InterpolatedSql(HttpRequest request)
        {
            string id = request.RouteValues["id"]?.ToString();
            // ruleid: vygl.csharp.injection.nhibernate-rawquery-taint
            var q = _session.CreateSQLQuery($"SELECT * FROM Users WHERE Id={id}");
            return Ok(q.List());
        }

        public IActionResult Safe(HttpRequest request)
        {
            string name = request.Query["name"];
            // ok: vygl.csharp.injection.nhibernate-rawquery-taint
            var q = _session.CreateSQLQuery("SELECT * FROM Users WHERE Name=:name");
            q.SetString("name", name);
            return Ok(q.List());
        }
    }
}
