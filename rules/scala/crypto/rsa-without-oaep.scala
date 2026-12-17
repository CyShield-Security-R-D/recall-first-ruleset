package licensing

import java.security.{PrivateKey, PublicKey}
import javax.crypto.Cipher

object LicenceSealer {

  def sealRaw(pub: PublicKey, licence: Array[Byte]): Array[Byte] = {
    // ruleid: vygl.scala.crypto.rsa-without-oaep
    val rsa = Cipher.getInstance("RSA/ECB/NoPadding")
    rsa.init(Cipher.ENCRYPT_MODE, pub)
    rsa.doFinal(licence)
  }

  def sealLegacy(pub: PublicKey, licence: Array[Byte]): Array[Byte] = {
    // ruleid: vygl.scala.crypto.rsa-without-oaep
    val rsa = javax.crypto.Cipher.getInstance("RSA/ECB/PKCS1Padding", "BC")
    rsa.init(Cipher.ENCRYPT_MODE, pub)
    rsa.doFinal(licence)
  }

  def openTextbook(priv: PrivateKey, sealed: Array[Byte]): Array[Byte] = {
    // ruleid: vygl.scala.crypto.rsa-without-oaep
    val rsa = Cipher.getInstance("rsa/none/nopadding")
    rsa.init(Cipher.DECRYPT_MODE, priv)
    rsa.doFinal(sealed)
  }

  def sealOaep(pub: PublicKey, licence: Array[Byte]): Array[Byte] = {
    // ok: vygl.scala.crypto.rsa-without-oaep
    val rsa = Cipher.getInstance("RSA/ECB/OAEPWithSHA-256AndMGF1Padding")
    rsa.init(Cipher.ENCRYPT_MODE, pub)
    rsa.doFinal(licence)
  }

  def sealPayload(key: javax.crypto.SecretKey, body: Array[Byte]): Array[Byte] = {
    // ok: vygl.scala.crypto.rsa-without-oaep
    val aes = Cipher.getInstance("AES/GCM/NoPadding")
    aes.init(Cipher.ENCRYPT_MODE, key)
    aes.doFinal(body)
  }
}
