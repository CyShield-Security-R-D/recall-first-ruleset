using Newtonsoft.Json;

namespace Vigil.Fixtures.DotnetCrypto
{
    public class JsonNetUsage
    {
        public object LoadAll(string json)
        {
            // ruleid: vygl.csharp.dotnet-crypto.typenamehandling-json-net
            var settings = new JsonSerializerSettings { TypeNameHandling = TypeNameHandling.All };
            return JsonConvert.DeserializeObject(json, settings);
        }

        public object LoadAuto(string json)
        {
            var settings = new JsonSerializerSettings();
            // ruleid: vygl.csharp.dotnet-crypto.typenamehandling-json-net
            settings.TypeNameHandling = TypeNameHandling.Auto;
            return JsonConvert.DeserializeObject(json, settings);
        }

        public T LoadSafe<T>(string json)
        {
            // ok: vygl.csharp.dotnet-crypto.typenamehandling-json-net
            var settings = new JsonSerializerSettings { TypeNameHandling = TypeNameHandling.None };
            return JsonConvert.DeserializeObject<T>(json, settings);
        }
    }
}
