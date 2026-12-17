require "openssl"

class SigningKeyStore
  def initialize(pem_path)
    @pem_path = pem_path
    @unlock_phrase = "correct-horse-battery"
  end

  def load_legacy
    # ruleid: vygl.ruby.crypto.hardcoded-rsa-passphrase
    OpenSSL::PKey::RSA.new(File.read(@pem_path), "winter-2019-deploy")
  end

  def load_from_ivar
    # ruleid: vygl.ruby.crypto.hardcoded-rsa-passphrase
    OpenSSL::PKey::RSA.new(File.read(@pem_path), @unlock_phrase)
  end

  def write_backup(keypair)
    aes = OpenSSL::Cipher.new("aes-256-cbc")
    # ruleid: vygl.ruby.crypto.hardcoded-rsa-passphrase
    File.write("/var/backups/signing.pem", keypair.export(aes, "backup-phrase-7"))
  end

  def write_escrow(keypair)
    escrow_phrase = "escrow!phrase"
    aes = OpenSSL::Cipher.new("aes-256-cbc")
    # ruleid: vygl.ruby.crypto.hardcoded-rsa-passphrase
    keypair.to_pem(aes, escrow_phrase)
  end
end

module ManagedKeys
  def self.load(pem_path)
    # ok: vygl.ruby.crypto.hardcoded-rsa-passphrase
    OpenSSL::PKey::RSA.new(File.read(pem_path), ENV.fetch("SIGNING_KEY_PHRASE"))
  end

  def self.export(keypair)
    phrase = Rails.application.credentials.signing_phrase
    aes = OpenSSL::Cipher.new("aes-256-cbc")
    # ok: vygl.ruby.crypto.hardcoded-rsa-passphrase
    keypair.export(aes, phrase)
  end

  def self.public_part(pem_path)
    # ok: vygl.ruby.crypto.hardcoded-rsa-passphrase
    OpenSSL::PKey::RSA.new(File.read(pem_path)).public_key.to_pem
  end
end
