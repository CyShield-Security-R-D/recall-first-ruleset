using System.ServiceModel;

namespace Vigil.Fixtures.Wcf
{
    public class CleartextSetup
    {
        public BasicHttpBinding BuildTransportCredentialOnly()
        {
            var b = new BasicHttpBinding();
            // ruleid: vygl.csharp.wcf.cleartext-basic-credentials
            b.Security.Mode = BasicHttpSecurityMode.TransportCredentialOnly;
            return b;
        }

        public BasicHttpBinding BuildBasicCredType()
        {
            var b = new BasicHttpBinding();
            // ruleid: vygl.csharp.wcf.cleartext-basic-credentials
            b.Security.Transport.ClientCredentialType = HttpClientCredentialType.Basic;
            return b;
        }

        public BasicHttpBinding BuildTransportCredentialOnlyCtor()
        {
            // ruleid: vygl.csharp.wcf.cleartext-basic-credentials
            return new BasicHttpBinding(BasicHttpSecurityMode.TransportCredentialOnly);
        }

        public BasicHttpBinding BuildSecure()
        {
            var b = new BasicHttpBinding(BasicHttpSecurityMode.Transport);
            // ok: vygl.csharp.wcf.cleartext-basic-credentials
            b.Security.Transport.ClientCredentialType = HttpClientCredentialType.Windows;
            return b;
        }
    }
}
