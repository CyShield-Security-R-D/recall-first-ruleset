using System.ServiceModel;
using System.ServiceModel.Description;

namespace Vigil.Fixtures.Wcf
{
    public class AuthzSetup
    {
        public void Configure(ServiceHost host)
        {
            var sab = host.Description.Behaviors.Find<ServiceAuthorizationBehavior>();
            // ruleid: vygl.csharp.wcf.principal-permission-mode-none
            sab.PrincipalPermissionMode = PrincipalPermissionMode.None;
        }

        public void ConfigureImpersonateAll(ServiceHost host)
        {
            var sab = host.Description.Behaviors.Find<ServiceAuthorizationBehavior>();
            // ruleid: vygl.csharp.wcf.principal-permission-mode-none
            sab.ImpersonateCallerForAllOperations = true;
        }

        public void ConfigureSafe(ServiceHost host)
        {
            var sab = host.Description.Behaviors.Find<ServiceAuthorizationBehavior>();
            // ok: vygl.csharp.wcf.principal-permission-mode-none
            sab.PrincipalPermissionMode = PrincipalPermissionMode.UseWindowsGroups;
        }
    }
}
