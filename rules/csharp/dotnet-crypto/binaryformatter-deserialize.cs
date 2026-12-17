using System.IO;
using System.Runtime.Serialization.Formatters.Binary;
using System.Text.Json;

namespace Vigil.Fixtures.DotnetCrypto
{
    public class BinaryFormatterUsage
    {
        public object Load(byte[] payload)
        {
            var formatter = new BinaryFormatter();
            using var ms = new MemoryStream(payload);

            // ruleid: vygl.csharp.dotnet-crypto.binaryformatter-deserialize
            return formatter.Deserialize(ms);
        }

        public object LoadInline(Stream stream)
        {
            // ruleid: vygl.csharp.dotnet-crypto.binaryformatter-deserialize
            return new BinaryFormatter().Deserialize(stream);
        }

        public object LoadUnsafe(Stream stream, byte[] header)
        {
            var formatter = new BinaryFormatter();
            // ruleid: vygl.csharp.dotnet-crypto.binaryformatter-deserialize
            return formatter.UnsafeDeserialize(stream, null);
        }

        public Session SafeLoad(string json)
        {
            // ok: vygl.csharp.dotnet-crypto.binaryformatter-deserialize
            return JsonSerializer.Deserialize<Session>(json);
        }
    }

    public class Session { }
}
