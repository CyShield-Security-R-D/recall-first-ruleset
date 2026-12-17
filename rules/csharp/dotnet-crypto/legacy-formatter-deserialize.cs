using System.IO;
using System.Runtime.Serialization.Formatters.Soap;
using System.Web.UI;
using System.Text.Json;

namespace Vigil.Fixtures.DotnetCrypto
{
    public class LegacyFormatterUsage
    {
        public object LoadSoap(Stream stream)
        {
            var formatter = new SoapFormatter();
            // ruleid: vygl.csharp.dotnet-crypto.legacy-formatter-deserialize
            return formatter.Deserialize(stream);
        }

        public object LoadViewState(string b64)
        {
            // ruleid: vygl.csharp.dotnet-crypto.legacy-formatter-deserialize
            return new LosFormatter().Deserialize(b64);
        }

        public object LoadState(Stream stream)
        {
            var formatter = new ObjectStateFormatter();
            // ruleid: vygl.csharp.dotnet-crypto.legacy-formatter-deserialize
            return formatter.Deserialize(stream);
        }

        public Order SafeLoad(string json)
        {
            // ok: vygl.csharp.dotnet-crypto.legacy-formatter-deserialize
            return JsonSerializer.Deserialize<Order>(json);
        }
    }

    public class Order { }
}
