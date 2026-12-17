using System.Security.Cryptography;

namespace Courier.KeyTransport
{
    public static class SessionKeyWrapper
    {
        public static byte[] WrapLegacy(RSA recipientKey, byte[] sessionKey)
        {
            // ruleid: vygl.csharp.crypto.rsapkcs1padding
            var wrapper = new RSAPKCS1KeyExchangeFormatter(recipientKey);
            return wrapper.CreateKeyExchange(sessionKey);
        }

        public static byte[] UnwrapLegacy(RSA ownKey, byte[] envelope)
        {
            // ruleid: vygl.csharp.crypto.rsapkcs1padding
            AsymmetricKeyExchangeDeformatter opener = new RSAPKCS1KeyExchangeDeformatter();
            opener.SetKey(ownKey);
            return opener.DecryptKeyExchange(envelope);
        }

        public static byte[] WrapOaep(RSA recipientKey, byte[] sessionKey)
        {
            // ok: vygl.csharp.crypto.rsapkcs1padding
            var wrapper = new RSAOAEPKeyExchangeFormatter(recipientKey);
            return wrapper.CreateKeyExchange(sessionKey);
        }

        public static byte[] UnwrapOaep(RSA ownKey, byte[] envelope)
        {
            // ok: vygl.csharp.crypto.rsapkcs1padding
            var opener = new RSAOAEPKeyExchangeDeformatter(ownKey);
            return opener.DecryptKeyExchange(envelope);
        }

        public static byte[] WrapDirect(RSA recipientKey, byte[] sessionKey)
        {
            // ok: vygl.csharp.crypto.rsapkcs1padding
            return recipientKey.Encrypt(sessionKey, RSAEncryptionPadding.OaepSHA256);
        }

        public static byte[] SignDigest(RSA ownKey, byte[] digest)
        {
            // Signature formatter, not a key-exchange formatter.
            // ok: vygl.csharp.crypto.rsapkcs1padding
            var signer = new RSAPKCS1SignatureFormatter(ownKey);
            signer.SetHashAlgorithm("SHA256");
            return signer.CreateSignature(digest);
        }
    }
}
