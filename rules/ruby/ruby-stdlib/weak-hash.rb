# Weak hashing algorithms used for security purposes.
require "digest"
require "openssl"

class Hasher
  def fingerprint(data)
    # ruleid: vygl.ruby.ruby-stdlib.weak-hash
    Digest::MD5.hexdigest(data)
  end

  def sha1_digest(data)
    # ruleid: vygl.ruby.ruby-stdlib.weak-hash
    Digest::SHA1.digest(data)
  end

  def openssl_md5(data)
    # ruleid: vygl.ruby.ruby-stdlib.weak-hash
    OpenSSL::Digest::SHA1.hexdigest(data)
  end

  def openssl_new(data)
    # ruleid: vygl.ruby.ruby-stdlib.weak-hash
    OpenSSL::Digest.new("MD5").update(data)
  end

  def incremental(data)
    # ruleid: vygl.ruby.ruby-stdlib.weak-hash
    md = Digest::MD5.new
    md.update(data)
    md.hexdigest
  end

  # Safe: SHA-256 for integrity.
  def strong(data)
    # ok: vygl.ruby.ruby-stdlib.weak-hash
    Digest::SHA256.hexdigest(data)
  end
end
