using System;
using System.ServiceModel;
using System.Xml;

namespace Vigil.Fixtures.Wcf
{
    public class QuotaSetup
    {
        public WSHttpBinding BuildUnbounded()
        {
            var b = new WSHttpBinding();
            // ruleid: vygl.csharp.wcf.unbounded-message-quotas
            b.MaxReceivedMessageSize = int.MaxValue;
            return b;
        }

        public NetTcpBinding BuildUnboundedLong()
        {
            var b = new NetTcpBinding();
            // ruleid: vygl.csharp.wcf.unbounded-message-quotas
            b.MaxReceivedMessageSize = long.MaxValue;
            return b;
        }

        public XmlDictionaryReaderQuotas BuildUnboundedReader()
        {
            var q = new XmlDictionaryReaderQuotas();
            // ruleid: vygl.csharp.wcf.unbounded-message-quotas
            q.MaxArrayLength = int.MaxValue;
            return q;
        }

        public WSHttpBinding BuildBounded()
        {
            var b = new WSHttpBinding();
            // ok: vygl.csharp.wcf.unbounded-message-quotas
            b.MaxReceivedMessageSize = 65536;
            return b;
        }
    }
}
