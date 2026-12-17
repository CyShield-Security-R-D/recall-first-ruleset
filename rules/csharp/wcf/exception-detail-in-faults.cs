using System.ServiceModel;
using System.ServiceModel.Description;

namespace Vigil.Fixtures.Wcf
{
    public class DebugSetup
    {
        public void Configure(ServiceHost host)
        {
            var sdb = host.Description.Behaviors.Find<ServiceDebugBehavior>();
            // ruleid: vygl.csharp.wcf.exception-detail-in-faults
            sdb.IncludeExceptionDetailInFaults = true;
        }

        public void ConfigureInitializer(ServiceHost host)
        {
            // ruleid: vygl.csharp.wcf.exception-detail-in-faults
            var sdb = new ServiceDebugBehavior { IncludeExceptionDetailInFaults = true };
            host.Description.Behaviors.Add(sdb);
        }

        public void ConfigureSafe(ServiceHost host)
        {
            var sdb = host.Description.Behaviors.Find<ServiceDebugBehavior>();
            // ok: vygl.csharp.wcf.exception-detail-in-faults
            sdb.IncludeExceptionDetailInFaults = false;
        }
    }

    // ruleid: vygl.csharp.wcf.exception-detail-in-faults
    [ServiceBehavior(IncludeExceptionDetailInFaults = true)]
    public class NoisyService
    {
    }
}
