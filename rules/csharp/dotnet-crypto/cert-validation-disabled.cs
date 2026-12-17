using System.Net;
using System.Net.Http;
using System.Security.Cryptography.X509Certificates;

namespace Vigil.Fixtures.DotnetCrypto
{
    public class TlsConfig
    {
        public void DisableGlobalValidation()
        {
            // ruleid: vygl.csharp.dotnet-crypto.cert-validation-disabled
            ServicePointManager.ServerCertificateValidationCallback = (s, cert, chain, errors) => true;
        }

        public HttpClient InsecureClient()
        {
            var handler = new HttpClientHandler();
            // ruleid: vygl.csharp.dotnet-crypto.cert-validation-disabled
            handler.ServerCertificateCustomValidationCallback = (msg, cert, chain, errors) => true;
            return new HttpClient(handler);
        }

        public HttpClient PinnedClient(string expectedThumbprint)
        {
            var handler = new HttpClientHandler();
            // ok: vygl.csharp.dotnet-crypto.cert-validation-disabled
            handler.ServerCertificateCustomValidationCallback = (msg, cert, chain, errors) =>
                errors == System.Net.Security.SslPolicyErrors.None &&
                cert.Thumbprint == expectedThumbprint;
            return new HttpClient(handler);
        }
    }
}
