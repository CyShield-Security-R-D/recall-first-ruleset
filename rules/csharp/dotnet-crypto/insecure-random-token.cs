using System;
using System.Security.Cryptography;

namespace Vigil.Fixtures.DotnetCrypto
{
    public class TokenGenerator
    {
        public byte[] WeakToken()
        {
            var rng = new Random();
            byte[] token = new byte[32];
            // ruleid: vygl.csharp.dotnet-crypto.insecure-random-token
            rng.NextBytes(token);
            return token;
        }

        public int WeakOtp()
        {
            var rng = new Random();
            // ruleid: vygl.csharp.dotnet-crypto.insecure-random-token
            return rng.Next(100000, 999999);
        }

        public int WeakSharedOtp()
        {
            // ruleid: vygl.csharp.dotnet-crypto.insecure-random-token
            return Random.Shared.Next(100000, 999999);
        }

        public byte[] StrongToken()
        {
            byte[] token = new byte[32];
            // ok: vygl.csharp.dotnet-crypto.insecure-random-token
            RandomNumberGenerator.Fill(token);
            return token;
        }
    }
}
