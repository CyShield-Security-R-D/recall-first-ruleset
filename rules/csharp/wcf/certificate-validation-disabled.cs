using System.ServiceModel;
using System.ServiceModel.Security;
using System.Security.Cryptography.X509Certificates;

namespace Vigil.Fixtures.Wcf
{
    public class CertSetup
    {
        public void ConfigureClient(ChannelFactory<object> factory)
        {
            var cred = factory.Credentials.ServiceCertificate.Authentication;
            // ruleid: vygl.csharp.wcf.certificate-validation-disabled
            cred.CertificateValidationMode = X509CertificateValidationMode.None;
        }

        public void ConfigurePeer(ChannelFactory<object> factory)
        {
            var cred = factory.Credentials.ServiceCertificate.Authentication;
            // ruleid: vygl.csharp.wcf.certificate-validation-disabled
            cred.CertificateValidationMode = X509CertificateValidationMode.PeerTrust;
        }

        public void ConfigureNoRevocation(ChannelFactory<object> factory)
        {
            var cred = factory.Credentials.ServiceCertificate.Authentication;
            // ruleid: vygl.csharp.wcf.certificate-validation-disabled
            cred.RevocationMode = X509RevocationMode.NoCheck;
        }

        public void ConfigureSecure(ChannelFactory<object> factory)
        {
            var cred = factory.Credentials.ServiceCertificate.Authentication;
            // ok: vygl.csharp.wcf.certificate-validation-disabled
            cred.CertificateValidationMode = X509CertificateValidationMode.ChainTrust;
        }
    }
}
