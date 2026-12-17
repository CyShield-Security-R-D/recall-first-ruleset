using System.Security.Cryptography;

namespace Vigil.Fixtures.DotnetCrypto
{
    public class CipherModeUsage
    {
        public Aes ConfigureEcb()
        {
            var aes = Aes.Create();
            // ruleid: vygl.csharp.dotnet-crypto.cipher-mode-ecb
            aes.Mode = CipherMode.ECB;
            return aes;
        }

        public Aes ConfigureEcbInline()
        {
            // ruleid: vygl.csharp.dotnet-crypto.cipher-mode-ecb
            var aes = new AesManaged { Mode = CipherMode.ECB };
            return aes;
        }

        public Aes ConfigureCbc()
        {
            var aes = Aes.Create();
            // ok: vygl.csharp.dotnet-crypto.cipher-mode-ecb
            aes.Mode = CipherMode.CBC;
            return aes;
        }
    }
}
