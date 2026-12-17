using System.Security.Cryptography;

namespace Vigil.Fixtures.DotnetCrypto
{
    public class PasswordHashing
    {
        public byte[] WeakDefault(string password, byte[] salt)
        {
            // ruleid: vygl.csharp.dotnet-crypto.weak-pbkdf2-iterations
            using var pbkdf2 = new Rfc2898DeriveBytes(password, salt, 1000, HashAlgorithmName.SHA256);
            return pbkdf2.GetBytes(32);
        }

        public byte[] WeakExplicit(string password, byte[] salt)
        {
            // ruleid: vygl.csharp.dotnet-crypto.weak-pbkdf2-iterations
            return Rfc2898DeriveBytes.Pbkdf2(password, salt, 5000, HashAlgorithmName.SHA256, 32);
        }

        public byte[] Strong(string password, byte[] salt)
        {
            // ok: vygl.csharp.dotnet-crypto.weak-pbkdf2-iterations
            using var pbkdf2 = new Rfc2898DeriveBytes(password, salt, 210000, HashAlgorithmName.SHA256);
            return pbkdf2.GetBytes(32);
        }
    }
}
