using System.Text;
using Microsoft.IdentityModel.Tokens;

namespace Lighthouse.Auth
{
    public class BeaconTokenRules
    {
        public TokenValidationParameters NeverExpires(string signingSecret)
        {
            // ruleid: vygl.csharp.session.jwt-no-expiry-validation
            TokenValidationParameters lax = new TokenValidationParameters
            {
                ValidIssuer = "beacon-auth",
                IssuerSigningKey = new SymmetricSecurityKey(Encoding.UTF8.GetBytes(signingSecret)),
                ValidateLifetime = false
            };
            return lax;
        }

        public TokenValidationParameters ExpiryOptional()
        {
            // ruleid: vygl.csharp.session.jwt-no-expiry-validation
            var rules = new TokenValidationParameters { RequireExpirationTime = false, ValidateAudience = true };
            return rules;
        }

        public void LoosenLater(TokenValidationParameters rules)
        {
            // ruleid: vygl.csharp.session.jwt-no-expiry-validation
            rules.ValidateLifetime = false;
            // ruleid: vygl.csharp.session.jwt-no-expiry-validation
            rules.RequireExpirationTime = false;
        }

        public TokenValidationParameters Enforced(string signingSecret)
        {
            // ok: vygl.csharp.session.jwt-no-expiry-validation
            var rules = new TokenValidationParameters
            {
                RequireExpirationTime = true, ValidateLifetime = true,
                ClockSkew = System.TimeSpan.FromMinutes(1)
            };
            // ok: vygl.csharp.session.jwt-no-expiry-validation
            rules.ValidateLifetime = true;
            // Turning off a different check is outside this rule's scope.
            // ok: vygl.csharp.session.jwt-no-expiry-validation
            rules.ValidateActor = false;
            return rules;
        }
    }
}
