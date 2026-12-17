using System.IO;
using System.Runtime.Serialization.Formatters.Binary;
using System.Text.Json;
using Microsoft.AspNetCore.Mvc;

namespace Vigil.Fixtures
{
    public class SessionController : ControllerBase
    {
        public object Load(byte[] payload)
        {
            var formatter = new BinaryFormatter();
            using var ms = new MemoryStream(payload);

            // ruleid: vygl.csharp.aspnetcore.binary-formatter-deserialization
            return formatter.Deserialize(ms);
        }

        public object LoadInline(Stream stream)
        {
            // ruleid: vygl.csharp.aspnetcore.binary-formatter-deserialization
            return new BinaryFormatter().Deserialize(stream);
        }

        public object SafeLoad(string json)
        {
            // ok: vygl.csharp.aspnetcore.binary-formatter-deserialization
            return JsonSerializer.Deserialize<SessionState>(json);
        }
    }

    public class SessionState { }
}
