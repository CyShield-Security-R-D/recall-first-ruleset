// License: MIT Copyright (c) 2022-Present GitLab B.V.
using System.Security.Cryptography;

class WeakCipherMode
{
  public static readonly int BlockBitSize = 128;
  public static readonly int KeyBitSize = 256;

  static void WeakCipher()
  {
    new AesManaged
    {
      KeySize = KeyBitSize,
      BlockSize = BlockBitSize,
      // ruleid: vygl.csharp.crypto.weakciphermode
      Mode = CipherMode.OFB,
      Padding = PaddingMode.PKCS7
    };

    var des = DES.Create();

    // ruleid: vygl.csharp.crypto.weakciphermode
    des.Mode = CipherMode.CTS;
  }

  static void Safe()
  {
    // ok: vygl.csharp.crypto.weakciphermode
    var gcm = new AesGcm(new byte[32]);
    // ok: vygl.csharp.crypto.weakciphermode
    var padding = PaddingMode.PKCS7;
  }
}
