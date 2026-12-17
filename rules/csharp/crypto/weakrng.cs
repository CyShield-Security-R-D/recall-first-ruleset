using System;
using System.Security.Cryptography;

namespace Courier.Tokens
{
    public class PickupCodeFactory
    {
        public string SixDigitCode()
        {
            Random dice = new Random();
            // ruleid: vygl.csharp.crypto.weakrng
            int code = dice.Next(100000, 999999);
            return code.ToString();
        }

        public byte[] ResetTokenBytes(int size)
        {
            byte[] token = new byte[size];
            Random seeded = new Random(Environment.TickCount);
            // ruleid: vygl.csharp.crypto.weakrng
            seeded.NextBytes(token);
            return token;
        }

        public double Jitter(Random shared)
        {
            // ruleid: vygl.csharp.crypto.weakrng
            double fraction = shared.NextDouble();
            return fraction * 250.0;
        }

        public byte[] StrongTokenBytes(int size)
        {
            byte[] token = new byte[size];
            RandomNumberGenerator csprng = RandomNumberGenerator.Create();
            // ok: vygl.csharp.crypto.weakrng
            csprng.GetBytes(token);
            return token;
        }

        public int StrongCode()
        {
            // ok: vygl.csharp.crypto.weakrng
            int code = RandomNumberGenerator.GetInt32(100000, 1000000);
            return code;
        }

        public string TraceId()
        {
            // ok: vygl.csharp.crypto.weakrng
            string id = Guid.NewGuid().ToString("N");
            return id;
        }
    }
}
