using System.ServiceModel;

namespace Vigil.Fixtures.Wcf
{
    public class CredentialSetup
    {
        public BasicHttpBinding NoAuthHttp()
        {
            var b = new BasicHttpBinding(BasicHttpSecurityMode.Transport);
            // ruleid: vygl.csharp.wcf.clientcredentialtype-none
            b.Security.Transport.ClientCredentialType = HttpClientCredentialType.None;
            return b;
        }

        public NetTcpBinding NoAuthTcp()
        {
            var b = new NetTcpBinding(SecurityMode.Transport);
            // ruleid: vygl.csharp.wcf.clientcredentialtype-none
            b.Security.Transport.ClientCredentialType = TcpClientCredentialType.None;
            return b;
        }

        public WSHttpBinding NoAuthMessage()
        {
            var b = new WSHttpBinding(SecurityMode.Message);
            // ruleid: vygl.csharp.wcf.clientcredentialtype-none
            b.Security.Message.ClientCredentialType = MessageCredentialType.None;
            return b;
        }

        public BasicHttpBinding WithAuth()
        {
            var b = new BasicHttpBinding(BasicHttpSecurityMode.Transport);
            // ok: vygl.csharp.wcf.clientcredentialtype-none
            b.Security.Transport.ClientCredentialType = HttpClientCredentialType.Windows;
            return b;
        }
    }
}
