using System.Security.Cryptography;

namespace Vigil.Fixtures.DotnetCrypto
{
    public class RsaUsage
    {
        public byte[] EncryptPkcs1(RSACryptoServiceProvider rsa, byte[] data)
        {
            // ruleid: vygl.csharp.dotnet-crypto.rsa-pkcs1-padding
            return rsa.Encrypt(data, false);
        }

        public byte[] EncryptPkcs1Modern(RSA rsa, byte[] data)
        {
            // ruleid: vygl.csharp.dotnet-crypto.rsa-pkcs1-padding
            return rsa.Encrypt(data, RSAEncryptionPadding.Pkcs1);
        }

        public byte[] EncryptOaep(RSA rsa, byte[] data)
        {
            // ok: vygl.csharp.dotnet-crypto.rsa-pkcs1-padding
            return rsa.Encrypt(data, RSAEncryptionPadding.OaepSHA256);
        }
    }
}
