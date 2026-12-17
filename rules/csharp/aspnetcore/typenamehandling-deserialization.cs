using Newtonsoft.Json;

namespace Vigil.Fixtures
{
    public class JsonConfig
    {
        public object Deserialize(string body)
        {
            var settings = new JsonSerializerSettings();
            // ruleid: vygl.csharp.aspnetcore.typenamehandling-deserialization
            settings.TypeNameHandling = TypeNameHandling.All;
            return JsonConvert.DeserializeObject(body, settings);
        }

        public object DeserializeInline(string body)
        {
            // ruleid: vygl.csharp.aspnetcore.typenamehandling-deserialization
            var settings = new JsonSerializerSettings { TypeNameHandling = TypeNameHandling.Auto };
            return JsonConvert.DeserializeObject(body, settings);
        }

        public object SafeDeserialize(string body)
        {
            // ok: vygl.csharp.aspnetcore.typenamehandling-deserialization
            var settings = new JsonSerializerSettings { TypeNameHandling = TypeNameHandling.None };
            return JsonConvert.DeserializeObject<Order>(body, settings);
        }
    }

    public class Order { }
}
