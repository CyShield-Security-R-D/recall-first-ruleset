using System.ServiceModel;
using System.ServiceModel.Description;

namespace Vigil.Fixtures.Wcf
{
    public class MetadataSetup
    {
        public void Configure(ServiceHost host)
        {
            var smb = new ServiceMetadataBehavior();
            // ruleid: vygl.csharp.wcf.metadata-http-get-enabled
            smb.HttpGetEnabled = true;
            host.Description.Behaviors.Add(smb);
        }

        public void ConfigureHttps(ServiceHost host)
        {
            var smb = new ServiceMetadataBehavior();
            // ruleid: vygl.csharp.wcf.metadata-http-get-enabled
            smb.HttpsGetEnabled = true;
            host.Description.Behaviors.Add(smb);
        }

        public void ConfigureInitializer(ServiceHost host)
        {
            // ruleid: vygl.csharp.wcf.metadata-http-get-enabled
            var smb = new ServiceMetadataBehavior { HttpGetEnabled = true };
            host.Description.Behaviors.Add(smb);
        }

        public void ConfigureSafe(ServiceHost host)
        {
            var smb = new ServiceMetadataBehavior();
            // ok: vygl.csharp.wcf.metadata-http-get-enabled
            smb.HttpGetEnabled = false;
            host.Description.Behaviors.Add(smb);
        }
    }
}
