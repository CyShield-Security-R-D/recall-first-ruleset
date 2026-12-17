# Insecure randomness for security-sensitive values.
require "securerandom"

class Tokens
  def generate_token
    # ruleid: vygl.ruby.ruby-stdlib.insecure-randomness
    rand(36**32).to_s(36)
  end

  def reset_password_code
    # ruleid: vygl.ruby.ruby-stdlib.insecure-randomness
    Random.rand(1_000_000).to_s.rjust(6, "0")
  end

  def session_secret
    # ruleid: vygl.ruby.ruby-stdlib.insecure-randomness
    Random.new.rand(2**128)
  end

  def otp
    # ruleid: vygl.ruby.ruby-stdlib.insecure-randomness
    format("%06d", rand(1_000_000))
  end

  # Safe: SecureRandom is a CSPRNG.
  def secure_token
    # ok: vygl.ruby.ruby-stdlib.insecure-randomness
    SecureRandom.hex(32)
  end

  # Safe: rand used for non-security simulation/jitter (method name not sensitive).
  def retry_jitter
    # ok: vygl.ruby.ruby-stdlib.insecure-randomness
    rand(0.0..1.0)
  end
end
