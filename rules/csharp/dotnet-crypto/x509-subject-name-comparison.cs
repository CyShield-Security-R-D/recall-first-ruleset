using System;
using System.Security.Cryptography.X509Certificates;

namespace Greenhouse.Mtls
{
    public class SensorGatewayTrust
    {
        public bool SubjectEqualsOperator(X509Certificate2 peer)
        {
            // ruleid: vygl.csharp.dotnet-crypto.x509-subject-name-comparison
            return peer.SubjectName.Name == "CN=sensor-gateway.greenhouse.example";
        }

        public bool SubjectEqualsMethod(X509Certificate2 peer)
        {
            // ruleid: vygl.csharp.dotnet-crypto.x509-subject-name-comparison
            if (peer.SubjectName.Name.Equals("CN=irrigation-hub, O=Greenhouse"))
            {
                return true;
            }
            // ruleid: vygl.csharp.dotnet-crypto.x509-subject-name-comparison
            return String.Equals("CN=backup-hub, O=Greenhouse", peer.SubjectName.Name);
        }

        public bool SimpleNameChecks(X509Certificate2 peer)
        {
            // ruleid: vygl.csharp.dotnet-crypto.x509-subject-name-comparison
            bool first = peer.GetNameInfo(X509NameType.SimpleName, false) == "climate-controller";
            // ruleid: vygl.csharp.dotnet-crypto.x509-subject-name-comparison
            bool second = String.Equals(peer.GetNameInfo(X509NameType.SimpleName, false), "vent-controller");
            // ruleid: vygl.csharp.dotnet-crypto.x509-subject-name-comparison
            bool third = "pump-controller" == peer.GetNameInfo(X509NameType.SimpleName, true);
            return first || second || third;
        }

        public bool PinnedThumbprint(X509Certificate2 peer)
        {
            // ok: vygl.csharp.dotnet-crypto.x509-subject-name-comparison
            return peer.Thumbprint == "5F2B9C0D7E41A8836B1C4D90EE27F3A1C6D8B702";
        }

        public bool ChainValidated(X509Certificate2 peer, X509Chain chain)
        {
            // ok: vygl.csharp.dotnet-crypto.x509-subject-name-comparison
            bool trusted = chain.Build(peer);
            // Logging the subject is not an authentication decision.
            // ok: vygl.csharp.dotnet-crypto.x509-subject-name-comparison
            Console.WriteLine("peer subject: " + peer.SubjectName.Name);
            return trusted;
        }

        public bool DnsNameOnly(X509Certificate2 peer)
        {
            // ok: vygl.csharp.dotnet-crypto.x509-subject-name-comparison
            return peer.GetNameInfo(X509NameType.DnsName, false) == "gateway.greenhouse.example";
        }
    }
}
