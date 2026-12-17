require "digest"
require "openssl"

module FirmwareManifest
  def self.short_id(image)
    # ruleid: vygl.ruby.crypto.weak-hash-sha224
    Digest::SHA224.hexdigest(image)
  end

  def self.incremental
    # ruleid: vygl.ruby.crypto.weak-hash-sha224
    OpenSSL::Digest::SHA224.new
  end

  def self.truncated(image)
    # ruleid: vygl.ruby.crypto.weak-hash-sha224
    OpenSSL::Digest.new("SHA512-224").digest(image)
  end

  def self.block_tag(device_key, block)
    # ruleid: vygl.ruby.crypto.weak-hash-sha224
    OpenSSL::HMAC.hexdigest("sha224", device_key, block)
  end

  def self.running_tag(device_key)
    # ruleid: vygl.ruby.crypto.weak-hash-sha224
    OpenSSL::HMAC.new(device_key, "SHA224")
  end

  def self.long_id(image)
    # ok: vygl.ruby.crypto.weak-hash-sha224
    Digest::SHA384.hexdigest(image)
  end

  def self.sha3_id(image)
    # ok: vygl.ruby.crypto.weak-hash-sha224
    OpenSSL::Digest.new("SHA3-256").digest(image)
  end

  def self.strong_block_tag(device_key, block)
    # ok: vygl.ruby.crypto.weak-hash-sha224
    OpenSSL::HMAC.hexdigest("sha512", device_key, block)
  end
end
