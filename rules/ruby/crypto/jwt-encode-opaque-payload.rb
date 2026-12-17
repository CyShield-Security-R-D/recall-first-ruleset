require "jwt"

class InviteTokenIssuer
  def initialize(signing_secret)
    @signing_secret = signing_secret
  end

  def for_member(member)
    # ruleid: vygl.ruby.crypto.jwt-encode-opaque-payload
    JWT.encode(member.attributes, @signing_secret, "HS256")
  end

  def for_request(form_fields)
    # ruleid: vygl.ruby.crypto.jwt-encode-opaque-payload
    JWT.encode(form_fields, @signing_secret)
  end

  def for_profile(profile)
    serialized = profile.as_json
    # ruleid: vygl.ruby.crypto.jwt-encode-opaque-payload
    JWT.encode serialized, @signing_secret, "HS512"
  end

  def minimal(member)
    # ok: vygl.ruby.crypto.jwt-encode-opaque-payload
    JWT.encode({ sub: member.id, exp: 2.hours.from_now.to_i }, @signing_secret, "HS256")
  end

  def curated(member)
    claims = { sub: member.id, scope: "invite" }
    # ok: vygl.ruby.crypto.jwt-encode-opaque-payload
    JWT.encode(claims, @signing_secret, "HS256")
  end

  def empty_marker
    # ok: vygl.ruby.crypto.jwt-encode-opaque-payload
    JWT.encode({}, @signing_secret)
  end
end
