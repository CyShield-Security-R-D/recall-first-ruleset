# Unsafe deserialization of attacker-controlled data.
require "yaml"
require "oj"

class SessionStore
  def load_yaml(params)
    blob = params[:data]
    # ruleid: vygl.ruby.ruby-stdlib.unsafe-deserialization
    YAML.load(blob)
  end

  def load_unsafe(request)
    body = request.body.read
    # ruleid: vygl.ruby.ruby-stdlib.unsafe-deserialization
    YAML.unsafe_load(body)
  end

  def load_marshal(cookies)
    raw = cookies[:session]
    # ruleid: vygl.ruby.ruby-stdlib.unsafe-deserialization
    Marshal.load(raw)
  end

  def load_marshal_restore(params)
    # ruleid: vygl.ruby.ruby-stdlib.unsafe-deserialization
    Marshal.restore(params[:blob])
  end

  def load_oj(params)
    json = params.fetch(:payload)
    # ruleid: vygl.ruby.ruby-stdlib.unsafe-deserialization
    Oj.load(json)
  end

  def load_oj_object(params)
    # ruleid: vygl.ruby.ruby-stdlib.unsafe-deserialization
    Oj.object_load(params[:payload])
  end

  def load_psych(request)
    body = request.body.read
    # ruleid: vygl.ruby.ruby-stdlib.unsafe-deserialization
    Psych.load(body)
  end

  def load_psych_unsafe(params)
    # ruleid: vygl.ruby.ruby-stdlib.unsafe-deserialization
    Psych.unsafe_load(params[:doc])
  end

  def load_ox(params)
    # ruleid: vygl.ruby.ruby-stdlib.unsafe-deserialization
    Ox.parse_obj(params[:xml])
  end

  def load_ox_load(request)
    # ruleid: vygl.ruby.ruby-stdlib.unsafe-deserialization
    Ox.load(request.raw_post, mode: :object)
  end

  def load_from_env
    blob = ENV["STATE"]
    # ruleid: vygl.ruby.ruby-stdlib.unsafe-deserialization
    Marshal.load(blob)
  end

  def load_from_stdin
    line = gets
    # ruleid: vygl.ruby.ruby-stdlib.unsafe-deserialization
    YAML.load(line)
  end

  # Safe: safe_load restricts permitted classes.
  def safe_yaml(params)
    blob = params[:data]
    # ok: vygl.ruby.ruby-stdlib.unsafe-deserialization
    YAML.safe_load(blob, permitted_classes: [Symbol])
  end

  # Safe: JSON parsing does not instantiate arbitrary objects.
  def safe_json(params)
    json = params[:payload]
    # ok: vygl.ruby.ruby-stdlib.unsafe-deserialization
    JSON.parse(json)
  end
end
