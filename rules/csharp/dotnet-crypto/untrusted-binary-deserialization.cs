using System.IO;
using System.Runtime.Serialization.Formatters.Binary;
using System.Text.Json;
using System.Web;

namespace Vigil.Fixtures.DotnetCrypto
{
    public class DeserializeController
    {
        public HttpRequest Request { get; set; }

        public object Load()
        {
            var formatter = new BinaryFormatter();
            var stream = this.Request.InputStream;
            // ruleid: vygl.csharp.dotnet-crypto.untrusted-binary-deserialization
            return formatter.Deserialize(stream);
        }

        public object LoadBody()
        {
            var formatter = new BinaryFormatter();
            // ruleid: vygl.csharp.dotnet-crypto.untrusted-binary-deserialization
            return formatter.Deserialize(this.Request.InputStream);
        }

        public Profile LoadSafe(string json)
        {
            // ok: vygl.csharp.dotnet-crypto.untrusted-binary-deserialization
            return JsonSerializer.Deserialize<Profile>(json);
        }
    }

    public class Profile { }
}
