# Weak / broken symmetric ciphers.
require "openssl"

class Crypto
  def encrypt_des(data, key)
    # ruleid: vygl.ruby.ruby-stdlib.weak-cipher
    cipher = OpenSSL::Cipher::DES.new(:CBC)
    cipher.encrypt
    cipher.key = key
    cipher.update(data) + cipher.final
  end

  def encrypt_rc4(data)
    # ruleid: vygl.ruby.ruby-stdlib.weak-cipher
    OpenSSL::Cipher.new("RC4")
  end

  def encrypt_3des(data)
    # ruleid: vygl.ruby.ruby-stdlib.weak-cipher
    OpenSSL::Cipher.new("DES-EDE3-CBC")
  end

  def encrypt_ecb(data)
    # ruleid: vygl.ruby.ruby-stdlib.weak-cipher
    OpenSSL::Cipher.new("aes-128-ecb")
  end

  # Safe: AES-256-GCM authenticated encryption.
  def encrypt_strong(data)
    # ok: vygl.ruby.ruby-stdlib.weak-cipher
    OpenSSL::Cipher.new("aes-256-gcm")
  end
end
