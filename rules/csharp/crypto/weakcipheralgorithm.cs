using System.IO;
using System.Security.Cryptography;

namespace Courier.Archive
{
    public class ParcelLabelCipher
    {
        public SymmetricAlgorithm OldSingleDes()
        {
            // ruleid: vygl.csharp.crypto.weakcipheralgorithm
            SymmetricAlgorithm algo = DES.Create();
            return algo;
        }

        public SymmetricAlgorithm OldProviders(int flavour)
        {
            if (flavour == 1)
            {
                // ruleid: vygl.csharp.crypto.weakcipheralgorithm
                return new DESCryptoServiceProvider();
            }
            if (flavour == 2)
            {
                // ruleid: vygl.csharp.crypto.weakcipheralgorithm
                return new TripleDESCryptoServiceProvider();
            }
            // ruleid: vygl.csharp.crypto.weakcipheralgorithm
            return new RC2CryptoServiceProvider();
        }

        public byte[] SealWithTripleDes(byte[] manifest, byte[] key, byte[] iv)
        {
            // ruleid: vygl.csharp.crypto.weakcipheralgorithm
            using var tdes = TripleDES.Create();
            // ruleid: vygl.csharp.crypto.weakcipheralgorithm
            var legacyRc2 = RC2.Create();
            legacyRc2.Dispose();
            return tdes.CreateEncryptor(key, iv).TransformFinalBlock(manifest, 0, manifest.Length);
        }

        public byte[] SealWithAes(byte[] manifest, byte[] key, byte[] iv)
        {
            // ok: vygl.csharp.crypto.weakcipheralgorithm
            using var aes = Aes.Create();
            aes.Key = key;
            aes.IV = iv;
            return aes.CreateEncryptor().TransformFinalBlock(manifest, 0, manifest.Length);
        }

        public AesGcm AuthenticatedCipher(byte[] key)
        {
            // ok: vygl.csharp.crypto.weakcipheralgorithm
            return new AesGcm(key);
        }

        public SymmetricAlgorithm ManagedAes()
        {
            // ok: vygl.csharp.crypto.weakcipheralgorithm
            return new AesCryptoServiceProvider();
        }
    }
}
