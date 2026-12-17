using Microsoft.IdentityModel.Tokens;
using System.Text;

namespace Vigil.Fixtures
{
    public class JwtSetup
    {
        public TokenValidationParameters Insecure(byte[] key)
        {
            var tvp = new TokenValidationParameters();
            // ruleid: vygl.csharp.aspnetcore.jwt-validation-disabled
            tvp.ValidateIssuerSigningKey = false;
            // ruleid: vygl.csharp.aspnetcore.jwt-validation-disabled
            tvp.ValidateIssuer = false;
            return tvp;
        }

        public TokenValidationParameters InlineInsecure()
        {
            // ruleid: vygl.csharp.aspnetcore.jwt-validation-disabled
            return new TokenValidationParameters { RequireSignedTokens = false };
        }

        public TokenValidationParameters Secure(byte[] key)
        {
            // ok: vygl.csharp.aspnetcore.jwt-validation-disabled
            return new TokenValidationParameters
            {
                ValidateIssuerSigningKey = true,
                IssuerSigningKey = new SymmetricSecurityKey(key),
                ValidateIssuer = true,
                ValidIssuer = "https://issuer.example",
                ValidateAudience = true,
                ValidAudience = "vigil-api",
                ValidateLifetime = true
            };
        }
    }
}
