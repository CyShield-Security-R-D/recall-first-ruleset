class ImportsController < ApplicationController
  def load_yaml
    blob = params[:data]
    # ruleid: vygl.ruby.rails.insecure-deserialization
    config = YAML.load(blob)
    render json: config
  end

  def load_yaml_unsafe
    # ruleid: vygl.ruby.rails.insecure-deserialization
    YAML.unsafe_load(params[:data])
  end

  def load_marshal
    raw = request.body.read
    # ruleid: vygl.ruby.rails.insecure-deserialization
    obj = Marshal.load(raw)
    obj.process
  end

  def load_marshal_restore
    # ruleid: vygl.ruby.rails.insecure-deserialization
    Marshal.restore(request.raw_post)
  end

  def load_psych
    # ruleid: vygl.ruby.rails.insecure-deserialization
    Psych.load(params[:doc])
  end

  def load_psych_unsafe
    # ruleid: vygl.ruby.rails.insecure-deserialization
    Psych.unsafe_load(cookies[:doc])
  end

  def load_oj
    payload = params[:payload]
    # ruleid: vygl.ruby.rails.insecure-deserialization
    Oj.load(payload)
  end

  def load_oj_object
    # ruleid: vygl.ruby.rails.insecure-deserialization
    Oj.object_load(request.body.read)
  end

  def load_ox
    # ruleid: vygl.ruby.rails.insecure-deserialization
    Ox.parse_obj(params[:xml])
  end

  def load_ox_load
    # ruleid: vygl.ruby.rails.insecure-deserialization
    Ox.load(request.raw_post, mode: :object)
  end

  def load_from_header
    # ruleid: vygl.ruby.rails.insecure-deserialization
    Marshal.load(request.headers["X-State"])
  end

  def safe_yaml
    blob = params[:data]
    # ok: vygl.ruby.rails.insecure-deserialization
    YAML.safe_load(blob, permitted_classes: [Symbol])
  end

  def safe_json
    # ok: vygl.ruby.rails.insecure-deserialization
    JSON.parse(params[:data])
  end
end
