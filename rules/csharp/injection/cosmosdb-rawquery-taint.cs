using Microsoft.Azure.Cosmos;
using Microsoft.AspNetCore.Mvc;

namespace Vigil.Fixtures
{
    public class DocumentController : ControllerBase
    {
        private readonly Container _container;

        public IActionResult Search(HttpRequest request)
        {
            string status = request.Query["status"];
            // ruleid: vygl.csharp.injection.cosmosdb-rawquery-taint
            var qd = new QueryDefinition("SELECT * FROM c WHERE c.Status='" + status + "'");
            // ruleid: vygl.csharp.injection.cosmosdb-rawquery-taint
            return Ok(_container.GetItemQueryIterator<Item>(qd));
        }

        public IActionResult Interpolated(HttpRequest request)
        {
            string id = request.Form["id"];
            // ruleid: vygl.csharp.injection.cosmosdb-rawquery-taint
            var qd = new QueryDefinition($"SELECT * FROM c WHERE c.id='{id}'");
            // ruleid: vygl.csharp.injection.cosmosdb-rawquery-taint
            return Ok(_container.GetItemQueryIterator<Item>(qd));
        }

        public IActionResult DirectIteratorConcat(HttpRequest request)
        {
            string name = request.RouteValues["name"]?.ToString();
            string sql = "SELECT * FROM c WHERE c.Name='" + name + "'";
            // ruleid: vygl.csharp.injection.cosmosdb-rawquery-taint
            return Ok(_container.GetItemQueryIterator<Item>(sql));
        }

        public IActionResult Safe(HttpRequest request)
        {
            // ok: vygl.csharp.injection.cosmosdb-rawquery-taint
            var qd = new QueryDefinition("SELECT * FROM c WHERE c.Status=@status");
            return Ok();
        }
    }
}
