using System.Web.Script.Serialization;

namespace Vigil.Fixtures.DotnetCrypto
{
    public class JsSerializerUsage
    {
        public object LoadTyped(string json)
        {
            // ruleid: vygl.csharp.dotnet-crypto.javascriptserializer-simpletyperesolver
            var serializer = new JavaScriptSerializer(new SimpleTypeResolver());
            return serializer.DeserializeObject(json);
        }

        public object LoadCustomResolver(string json, JavaScriptTypeResolver resolver)
        {
            // ruleid: vygl.csharp.dotnet-crypto.javascriptserializer-simpletyperesolver
            var serializer = new JavaScriptSerializer(resolver);
            return serializer.DeserializeObject(json);
        }

        public T SafeLoad<T>(string json)
        {
            // ok: vygl.csharp.dotnet-crypto.javascriptserializer-simpletyperesolver
            var serializer = new JavaScriptSerializer();
            return serializer.Deserialize<T>(json);
        }
    }
}
