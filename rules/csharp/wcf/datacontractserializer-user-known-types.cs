using System;
using System.Collections.Generic;
using System.IO;
using System.Runtime.Serialization;
using System.ServiceModel;

namespace Vigil.Fixtures.Wcf
{
    [ServiceContract]
    public interface IPayloadService
    {
        [OperationContract]
        object Read(string typeName, Stream body);
    }

    public class PayloadService : IPayloadService
    {
        public object Read(string typeName, Stream body)
        {
            Type t = Type.GetType(typeName);
            var known = new List<Type> { typeof(string) };
            // ruleid: vygl.csharp.wcf.datacontractserializer-user-known-types
            known.Add(t);
            // ruleid: vygl.csharp.wcf.datacontractserializer-user-known-types
            var ser = new DataContractSerializer(typeof(object), known);
            return ser.ReadObject(body);
        }

        public object ReadCtor(string typeName, Stream body)
        {
            Type t = Type.GetType(typeName);
            // ruleid: vygl.csharp.wcf.datacontractserializer-user-known-types
            var ser = new DataContractSerializer(typeof(object), new[] { t });
            return ser.ReadObject(body);
        }

        public object ReadSafe(Stream body)
        {
            var known = new List<Type> { typeof(string), typeof(int) };
            // ok: vygl.csharp.wcf.datacontractserializer-user-known-types
            var ser = new DataContractSerializer(typeof(object), known);
            return ser.ReadObject(body);
        }

        public object ReadNoKnownTypes(Stream body)
        {
            // ok: vygl.csharp.wcf.datacontractserializer-user-known-types
            var ser = new DataContractSerializer(typeof(string));
            return ser.ReadObject(body);
        }
    }
}
