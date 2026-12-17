using System.Net;
using System.Net.Security;
using System.Security.Authentication;

namespace Vigil.Fixtures.DotnetCrypto
{
    public class TlsProtocolConfig
    {
        public void ForceTls10()
        {
            // ruleid: vygl.csharp.dotnet-crypto.insecure-tls-protocol
            ServicePointManager.SecurityProtocol = SecurityProtocolType.Tls;
        }

        public void ForceSsl3()
        {
            // ruleid: vygl.csharp.dotnet-crypto.insecure-tls-protocol
            ServicePointManager.SecurityProtocol = SecurityProtocolType.Ssl3;
        }

        public void ServerLegacy(SslServerAuthenticationOptions opts)
        {
            // ruleid: vygl.csharp.dotnet-crypto.insecure-tls-protocol
            opts.EnabledSslProtocols = SslProtocols.Tls11;
        }

        public void Modern()
        {
            // ok: vygl.csharp.dotnet-crypto.insecure-tls-protocol
            ServicePointManager.SecurityProtocol = SecurityProtocolType.Tls12 | SecurityProtocolType.Tls13;
        }
    }
}
