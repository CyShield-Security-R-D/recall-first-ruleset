using System.Security.Cryptography;

namespace Vigil.Fixtures.DotnetCrypto
{
    public class HashUsage
    {
        public byte[] HashMd5(byte[] data)
        {
            // ruleid: vygl.csharp.dotnet-crypto.weak-hash-algorithm
            using var md5 = new MD5CryptoServiceProvider();
            return md5.ComputeHash(data);
        }

        public byte[] HashSha1(byte[] data)
        {
            // ruleid: vygl.csharp.dotnet-crypto.weak-hash-algorithm
            using var sha1 = SHA1.Create();
            return sha1.ComputeHash(data);
        }

        public byte[] HashSha1Named(byte[] data)
        {
            // ruleid: vygl.csharp.dotnet-crypto.weak-hash-algorithm
            using var algo = HashAlgorithm.Create("SHA1");
            return algo.ComputeHash(data);
        }

        public byte[] HashSafe(byte[] data)
        {
            // ok: vygl.csharp.dotnet-crypto.weak-hash-algorithm
            using var sha256 = SHA256.Create();
            return sha256.ComputeHash(data);
        }
    }
}
