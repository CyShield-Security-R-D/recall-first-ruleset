using MongoDB.Bson;
using MongoDB.Driver;
using Microsoft.AspNetCore.Mvc;

namespace Vigil.Fixtures
{
    public class UserController : ControllerBase
    {
        private readonly IMongoCollection<User> _users;

        public IActionResult SearchByFilter(HttpRequest request)
        {
            string filterJson = request.Query["filter"];
            // ruleid: vygl.csharp.injection.mongodb-bsondocument-taint
            var filterDoc = BsonDocument.Parse(filterJson);
            return Ok(_users.Find(filterDoc).ToList());
        }

        public IActionResult WhereJs(HttpRequest request)
        {
            string jsExpr = request.Form["expr"];
            // ruleid: vygl.csharp.injection.mongodb-bsondocument-taint
            var filter = new BsonDocument("$where", jsExpr);
            return Ok(_users.Find(filter).ToList());
        }

        public IActionResult InterpolatedFilter(HttpRequest request)
        {
            string name = request.Query["name"];
            // ruleid: vygl.csharp.injection.mongodb-bsondocument-taint
            var filterDoc = BsonDocument.Parse("{\"Name\": \"" + name + "\"}");
            return Ok(_users.Find(filterDoc).ToList());
        }

        public IActionResult Safe(HttpRequest request)
        {
            string name = request.Query["name"];
            // ok: vygl.csharp.injection.mongodb-bsondocument-taint
            var filter = Builders<User>.Filter.Eq(u => u.Name, name);
            return Ok(_users.Find(filter).ToList());
        }
    }
}
