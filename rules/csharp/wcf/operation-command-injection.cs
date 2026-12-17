using System.Diagnostics;
using System.ServiceModel;
using System.ServiceModel.Channels;

namespace Vigil.Fixtures.Wcf
{
    [ServiceContract]
    public interface IAdminService
    {
        [OperationContract]
        void Ping(string host);

        [OperationContract]
        void RunReport(string name);

        [OperationContract]
        void SetExecutable(string exe);

        [OperationContract]
        void RunWithArgs(string args);

        [OperationContract]
        void ProcessMessage(Message msg);
    }

    public class AdminService : IAdminService
    {
        // taint via string param -> Process.Start(cmd, args)
        public void Ping(string host)
        {
            // ruleid: vygl.csharp.wcf.operation-command-injection
            Process.Start("cmd.exe", "/c ping " + host);
        }

        // taint via string param -> Process.Start(taintedExe)
        public void RunReport(string name)
        {
            string cmd = "report-" + name + ".bat";
            // ruleid: vygl.csharp.wcf.operation-command-injection
            Process.Start(cmd);
        }

        // taint via string param -> psi.FileName = tainted
        public void SetExecutable(string exe)
        {
            var psi = new ProcessStartInfo();
            // ruleid: vygl.csharp.wcf.operation-command-injection
            psi.FileName = exe;
            // ruleid: vygl.csharp.wcf.operation-command-injection
            Process.Start(psi);
        }

        // taint via string param -> psi.Arguments = tainted
        public void RunWithArgs(string args)
        {
            var psi = new ProcessStartInfo("myapp.exe");
            // ruleid: vygl.csharp.wcf.operation-command-injection
            psi.Arguments = args;
            // ruleid: vygl.csharp.wcf.operation-command-injection
            Process.Start(psi);
        }

        // taint via Message.GetBody -> new ProcessStartInfo(tainted)
        public void ProcessMessage(Message msg)
        {
            string body = msg.GetBody<string>(new System.Runtime.Serialization.DataContractSerializer(typeof(string)));
            // ruleid: vygl.csharp.wcf.operation-command-injection
            var psi = new ProcessStartInfo(body);
            // ruleid: vygl.csharp.wcf.operation-command-injection
            Process.Start(psi);
        }

        // SAFE: constant exe + constant args
        public void RunFixed()
        {
            // ok: vygl.csharp.wcf.operation-command-injection
            Process.Start("cleanup.exe");
        }

        // SAFE: constant psi with constant args
        public void SafeFixed()
        {
            var psi = new ProcessStartInfo("backup.exe");
            // ok: vygl.csharp.wcf.operation-command-injection
            psi.Arguments = "--full";
            Process.Start(psi);
        }
    }
}
