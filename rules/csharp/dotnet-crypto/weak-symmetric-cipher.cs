using System.Security.Cryptography;

namespace Vigil.Fixtures.DotnetCrypto
{
    public class CipherUsage
    {
        public SymmetricAlgorithm UseDes()
        {
            // ruleid: vygl.csharp.dotnet-crypto.weak-symmetric-cipher
            return new DESCryptoServiceProvider();
        }

        public SymmetricAlgorithm UseTripleDes()
        {
            // ruleid: vygl.csharp.dotnet-crypto.weak-symmetric-cipher
            return TripleDES.Create();
        }

        public SymmetricAlgorithm UseRc2()
        {
            // ruleid: vygl.csharp.dotnet-crypto.weak-symmetric-cipher
            return new RC2CryptoServiceProvider();
        }

        public SymmetricAlgorithm UseAes()
        {
            // ok: vygl.csharp.dotnet-crypto.weak-symmetric-cipher
            return Aes.Create();
        }
    }
}
