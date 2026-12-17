using System.Collections;
using System.Runtime.Remoting.Channels;
using System.Runtime.Remoting.Channels.Tcp;
using System.Runtime.Serialization.Formatters;

namespace Vigil.Fixtures.Wcf
{
    public class RemotingSetup
    {
        public void RegisterFull()
        {
            var provider = new BinaryServerFormatterSinkProvider();
            // ruleid: vygl.csharp.wcf.remoting-typefilterlevel-full
            provider.TypeFilterLevel = TypeFilterLevel.Full;
            var channel = new TcpChannel(new Hashtable(), null, provider);
            ChannelServices.RegisterChannel(channel, false);
        }

        public void RegisterFullInitializer()
        {
            // ruleid: vygl.csharp.wcf.remoting-typefilterlevel-full
            var provider = new BinaryServerFormatterSinkProvider { TypeFilterLevel = TypeFilterLevel.Full };
            var channel = new TcpChannel(new Hashtable(), null, provider);
            ChannelServices.RegisterChannel(channel, false);
        }

        public void RegisterProps()
        {
            var props = new Hashtable();
            // ruleid: vygl.csharp.wcf.remoting-typefilterlevel-full
            props["typeFilterLevel"] = "Full";
        }

        public void RegisterSafe()
        {
            var provider = new BinaryServerFormatterSinkProvider();
            // ok: vygl.csharp.wcf.remoting-typefilterlevel-full
            provider.TypeFilterLevel = TypeFilterLevel.Low;
            var channel = new TcpChannel(new Hashtable(), null, provider);
            ChannelServices.RegisterChannel(channel, false);
        }
    }
}
