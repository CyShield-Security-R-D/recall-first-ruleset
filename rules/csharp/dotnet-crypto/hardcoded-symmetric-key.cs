using System.Security.Cryptography;
using System.Text;

namespace Vigil.Fixtures.DotnetCrypto
{
    public class KeyManagement
    {
        public Aes HardcodedKey()
        {
            var aes = Aes.Create();
            // ruleid: vygl.csharp.dotnet-crypto.hardcoded-symmetric-key
            aes.Key = Encoding.UTF8.GetBytes("0123456789abcdef0123456789abcdef");
            return aes;
        }

        public Aes HardcodedByteArrayKey()
        {
            var aes = Aes.Create();
            // ruleid: vygl.csharp.dotnet-crypto.hardcoded-symmetric-key
            aes.Key = new byte[] { 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16 };
            return aes;
        }

        public Aes StaticIv()
        {
            var aes = Aes.Create();
            // ruleid: vygl.csharp.dotnet-crypto.hardcoded-symmetric-key
            aes.IV = Encoding.UTF8.GetBytes("0000000000000000");
            return aes;
        }

        public Aes RandomKey()
        {
            var aes = Aes.Create();
            // ok: vygl.csharp.dotnet-crypto.hardcoded-symmetric-key
            aes.Key = RandomNumberGenerator.GetBytes(32);
            aes.GenerateIV();
            return aes;
        }
    }
}
