require "digest"
require "openssl"

class AttachmentFingerprint
  def etag(bytes)
    # ruleid: vygl.ruby.crypto.weak-hash-sha1
    Digest::SHA1.hexdigest(bytes)
  end

  def streaming(io)
    # ruleid: vygl.ruby.crypto.weak-hash-sha1
    hasher = Digest::SHA1.new
    hasher.update(io.read(8192)) until io.eof?
    hasher
  end

  def legacy_checksum(bytes)
    # ruleid: vygl.ruby.crypto.weak-hash-sha1
    OpenSSL::Digest::SHA1.digest(bytes)
  end

  def named(bytes)
    # ruleid: vygl.ruby.crypto.weak-hash-sha1
    OpenSSL::Digest.new("sha1").update(bytes).hexdigest
  end

  def callback_mac(shared, body)
    # ruleid: vygl.ruby.crypto.weak-hash-sha1
    OpenSSL::HMAC.hexdigest("SHA1", shared, body)
  end

  def modern_etag(bytes)
    # ok: vygl.ruby.crypto.weak-hash-sha1
    Digest::SHA256.hexdigest(bytes)
  end

  def modern_named(bytes)
    # ok: vygl.ruby.crypto.weak-hash-sha1
    OpenSSL::Digest.new("sha384").update(bytes).hexdigest
  end

  def modern_mac(shared, body)
    # ok: vygl.ruby.crypto.weak-hash-sha1
    OpenSSL::HMAC.hexdigest("SHA256", shared, body)
  end

  def wide_checksum(bytes)
    # ok: vygl.ruby.crypto.weak-hash-sha1
    OpenSSL::Digest::SHA512.digest(bytes)
  end
end
