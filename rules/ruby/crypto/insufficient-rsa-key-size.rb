require "openssl"

module DeviceEnrollment
  MODULUS_BITS = 3072

  def self.legacy_handset_key
    # ruleid: vygl.ruby.crypto.insufficient-rsa-key-size
    handset = OpenSSL::PKey::RSA.new(1024)
    handset.to_pem
  end

  def self.embedded_sensor_key
    # ruleid: vygl.ruby.crypto.insufficient-rsa-key-size
    OpenSSL::PKey::RSA.generate(768, 65537)
  end

  def self.almost_enough
    # ruleid: vygl.ruby.crypto.insufficient-rsa-key-size
    pair = OpenSSL::PKey::RSA.generate(2047)
    pair.public_key
  end

  def self.gateway_key
    # ok: vygl.ruby.crypto.insufficient-rsa-key-size
    gateway = OpenSSL::PKey::RSA.new(2048)
    gateway.to_pem
  end

  def self.root_key
    # ok: vygl.ruby.crypto.insufficient-rsa-key-size
    OpenSSL::PKey::RSA.generate(4096, 65537).to_der
  end

  def self.configured_key
    # ok: vygl.ruby.crypto.insufficient-rsa-key-size
    OpenSSL::PKey::RSA.generate(MODULUS_BITS)
  end

  def self.imported_key(pem_text)
    # ok: vygl.ruby.crypto.insufficient-rsa-key-size
    OpenSSL::PKey::RSA.new(pem_text)
  end
end
