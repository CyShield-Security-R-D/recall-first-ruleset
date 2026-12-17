using System;
using System.IdentityModel.Selectors;
using System.IdentityModel.Tokens;
using System.Security.Cryptography.X509Certificates;

namespace Vigil.Fixtures.Wcf
{
    public class AcceptAllUserValidator : UserNamePasswordValidator
    {
        // ruleid: vygl.csharp.wcf.accept-all-credential-validator
        public override void Validate(string userName, string password)
        {
        }
    }

    public class AcceptAllCertValidator : X509CertificateValidator
    {
        // ruleid: vygl.csharp.wcf.accept-all-credential-validator
        public override void Validate(X509Certificate2 certificate)
        {
        }
    }

    public class RealUserValidator : UserNamePasswordValidator
    {
        // ok: vygl.csharp.wcf.accept-all-credential-validator
        public override void Validate(string userName, string password)
        {
            if (userName != "svc" || password != Environment.GetEnvironmentVariable("SVC_PW"))
            {
                throw new SecurityTokenValidationException("invalid credentials");
            }
        }
    }
}
