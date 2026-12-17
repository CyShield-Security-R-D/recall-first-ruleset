using System.Threading.Tasks;
using Microsoft.AspNetCore.Identity;

namespace Bookshelf.Accounts
{
    public class Member : IdentityUser { }

    public class SignInFlow
    {
        private readonly SignInManager<Member> _gate;

        public SignInFlow(SignInManager<Member> gate) { _gate = gate; }

        public async Task<bool> WebLogin(string handle, string secret, bool keepSession)
        {
            // ruleid: vygl.csharp.aspnetcore.identity-lockout-disabled
            var outcome = await _gate.PasswordSignInAsync(handle, secret, keepSession, lockoutOnFailure: false);
            return outcome.Succeeded;
        }

        public async Task<bool> WebLoginPositional(string handle, string secret)
        {
            // ruleid: vygl.csharp.aspnetcore.identity-lockout-disabled
            var outcome = await _gate.PasswordSignInAsync(handle, secret, true, false);
            return outcome.Succeeded;
        }

        public async Task<bool> ApiLogin(Member who, string secret)
        {
            // ruleid: vygl.csharp.aspnetcore.identity-lockout-disabled
            var probe = await _gate.CheckPasswordSignInAsync(who, secret, lockoutOnFailure: false);
            // ruleid: vygl.csharp.aspnetcore.identity-lockout-disabled
            var again = await _gate.CheckPasswordSignInAsync(who, secret, false);
            return probe.Succeeded && again.Succeeded;
        }

        public async Task<bool> ThrottledLogin(Member who, string handle, string secret, bool keepSession)
        {
            // ok: vygl.csharp.aspnetcore.identity-lockout-disabled
            var first = await _gate.PasswordSignInAsync(handle, secret, keepSession, lockoutOnFailure: true);
            // ok: vygl.csharp.aspnetcore.identity-lockout-disabled
            var second = await _gate.CheckPasswordSignInAsync(who, secret, true);
            // ok: vygl.csharp.aspnetcore.identity-lockout-disabled
            var third = await _gate.PasswordSignInAsync(handle, secret, false, true);
            return first.Succeeded || second.Succeeded || third.Succeeded;
        }
    }
}
