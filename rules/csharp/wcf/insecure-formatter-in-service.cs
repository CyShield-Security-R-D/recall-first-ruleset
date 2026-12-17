using System.IO;
using System.Runtime.Serialization.Formatters.Binary;
using System.Runtime.Serialization.Formatters.Soap;
using System.Text.Json;
using System.ServiceModel;

namespace Vigil.Fixtures.Wcf
{
    [ServiceContract]
    public interface ISessionService
    {
        [OperationContract]
        object Restore(byte[] state);

        [OperationContract]
        object RestoreSoap(Stream s);
    }

    public class SessionService : ISessionService
    {
        public object Restore(byte[] state)
        {
            using var ms = new MemoryStream(state);
            var formatter = new BinaryFormatter();
            // ruleid: vygl.csharp.wcf.insecure-formatter-in-service
            return formatter.Deserialize(ms);
        }

        public object RestoreSoap(Stream s)
        {
            var formatter = new SoapFormatter();
            // ruleid: vygl.csharp.wcf.insecure-formatter-in-service
            return formatter.Deserialize(s);
        }

        public object SafeRestore(string json)
        {
            // ok: vygl.csharp.wcf.insecure-formatter-in-service
            return JsonSerializer.Deserialize<object>(json);
        }
    }

    // Not a service implementation (no interface) — formatter still risky but out of scope here.
    public static class LocalCache
    {
        public static object LoadLocal(Stream s)
        {
            var formatter = new BinaryFormatter();
            // ok: vygl.csharp.wcf.insecure-formatter-in-service
            return formatter.Deserialize(s);
        }
    }
}
