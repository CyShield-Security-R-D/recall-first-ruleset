using System;
using System.IO;
using System.Runtime.Serialization;
using System.ServiceModel;

namespace Vigil.Fixtures.Wcf
{
    [ServiceContract]
    public interface IDocumentService
    {
        [OperationContract]
        object Load(byte[] payload);
    }

    public class DocumentService : IDocumentService
    {
        public object Load(byte[] payload)
        {
            byte[] data = Convert.FromBase64String(Convert.ToBase64String(payload));
            using var ms = new MemoryStream(data);
            var ser = new NetDataContractSerializer();
            // ruleid: vygl.csharp.wcf.netdatacontractserializer-deserialization
            return ser.Deserialize(ms);
        }

        public object LoadReadObject(Stream stream)
        {
            var ser = new NetDataContractSerializer();
            // ruleid: vygl.csharp.wcf.netdatacontractserializer-deserialization
            return ser.ReadObject(stream);
        }

        public object LoadInline(System.ServiceModel.Channels.Message msg)
        {
            Stream body = msg.GetBody<Stream>();
            // ruleid: vygl.csharp.wcf.netdatacontractserializer-deserialization
            return new NetDataContractSerializer().Deserialize(body);
        }

        public object SafeLoad(Stream stream)
        {
            var ser = new DataContractSerializer(typeof(string));
            // ok: vygl.csharp.wcf.netdatacontractserializer-deserialization
            return ser.ReadObject(stream);
        }

        // GetBody<T>() on a NON-WCF-Message object (a local envelope POCO), outside any
        // request scope: the old unanchored `$M.GetBody<$T>(...)` matched this; the
        // type-anchored rule must not.
        public object LoadFromLocalEnvelope(LocalEnvelope env)
        {
            string body = env.GetBody<string>();
            var ser = new NetDataContractSerializer();
            // ok: vygl.csharp.wcf.netdatacontractserializer-deserialization
            return ser.Deserialize(new StringReader(body));
        }
    }

    public class LocalEnvelope
    {
        public string GetBody<T>() => "";
    }
}
