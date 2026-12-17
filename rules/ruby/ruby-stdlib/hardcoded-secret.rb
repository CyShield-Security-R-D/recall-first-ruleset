# Hardcoded credentials and secrets.

class Config
  # ruleid: vygl.ruby.ruby-stdlib.hardcoded-secret
  DB_PASSWORD = "s3cr3t-prod-password"

  def initialize
    # ruleid: vygl.ruby.ruby-stdlib.hardcoded-secret
    @api_key = "sk_live_a1b2c3d4e5f6g7h8"
    # ruleid: vygl.ruby.ruby-stdlib.hardcoded-secret
    @secret_token = "9f8e7d6c5b4a3210ffee"
  end

  def aws
    # ruleid: vygl.ruby.ruby-stdlib.hardcoded-secret
    aws_secret_access_key = "wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY"
    aws_secret_access_key
  end

  def settings
    {
      # ruleid: vygl.ruby.ruby-stdlib.hardcoded-secret
      password: "hunter2hunter2"
    }
  end

  # Safe: secret loaded from the environment at runtime.
  def from_env
    # ok: vygl.ruby.ruby-stdlib.hardcoded-secret
    password = ENV.fetch("DB_PASSWORD")
    password
  end

  # Safe: empty default, not a real secret.
  def placeholder
    # ok: vygl.ruby.ruby-stdlib.hardcoded-secret
    api_key = ""
    api_key
  end
end
