using System.ServiceModel;

namespace Vigil.Fixtures.Wcf
{
    public class BindingSetup
    {
        public WSHttpBinding BuildInsecure()
        {
            var binding = new WSHttpBinding();
            // ruleid: vygl.csharp.wcf.message-security-none
            binding.Security.Mode = SecurityMode.None;
            return binding;
        }

        public BasicHttpBinding BuildInsecureBasic()
        {
            var binding = new BasicHttpBinding();
            // ruleid: vygl.csharp.wcf.message-security-none
            binding.Security.Mode = BasicHttpSecurityMode.None;
            return binding;
        }

        public NetTcpBinding BuildInsecureCtor()
        {
            // ruleid: vygl.csharp.wcf.message-security-none
            return new NetTcpBinding(SecurityMode.None);
        }

        public WSHttpBinding BuildSecure()
        {
            var binding = new WSHttpBinding();
            // ok: vygl.csharp.wcf.message-security-none
            binding.Security.Mode = SecurityMode.Transport;
            return binding;
        }

        public NetTcpBinding BuildSecureCtor()
        {
            // ok: vygl.csharp.wcf.message-security-none
            return new NetTcpBinding(SecurityMode.TransportWithMessageCredential);
        }
    }
}
