using System.Text;

namespace Courier.Integrity
{
    public class ManifestFingerprint
    {
        public byte[] Md5Provider(byte[] blob)
        {
            // ruleid: vygl.csharp.crypto.weakhashingfunction
            var digester = new MD5CryptoServiceProvider();
            return digester.ComputeHash(blob);
        }

        public byte[] Sha1Provider(string receipt)
        {
            // ruleid: vygl.csharp.crypto.weakhashingfunction
            using (var digester = new SHA1CryptoServiceProvider())
            {
                return digester.ComputeHash(Encoding.UTF8.GetBytes(receipt));
            }
        }

        public byte[] Md5Factory(byte[] blob)
        {
            // ruleid: vygl.csharp.crypto.weakhashingfunction
            var md5 = System.Security.Cryptography.MD5.Create();
            return md5.ComputeHash(blob);
        }

        public byte[] Sha1Factory(byte[] blob)
        {
            // ruleid: vygl.csharp.crypto.weakhashingfunction
            var sha1 = System.Security.Cryptography.SHA1.Create();
            return sha1.ComputeHash(blob);
        }

        public byte[] Sha256Factory(byte[] blob)
        {
            // ok: vygl.csharp.crypto.weakhashingfunction
            var sha256 = System.Security.Cryptography.SHA256.Create();
            return sha256.ComputeHash(blob);
        }

        public byte[] Sha512Provider(byte[] blob)
        {
            // ok: vygl.csharp.crypto.weakhashingfunction
            var digester = new SHA512CryptoServiceProvider();
            return digester.ComputeHash(blob);
        }

        public byte[] KeyedTag(byte[] key, byte[] blob)
        {
            // ok: vygl.csharp.crypto.weakhashingfunction
            using var mac = new System.Security.Cryptography.HMACSHA256(key);
            return mac.ComputeHash(blob);
        }
    }
}
