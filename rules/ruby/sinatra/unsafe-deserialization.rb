require "sinatra"
require "yaml"

post "/import" do
  data = params[:data]
  # ruleid: vygl.ruby.sinatra.unsafe-deserialization
  obj = YAML.load(data)
  obj.inspect
end

post "/import_unsafe" do
  # ruleid: vygl.ruby.sinatra.unsafe-deserialization
  YAML.unsafe_load(params[:data])
end

post "/restore" do
  blob = request.body.read
  # ruleid: vygl.ruby.sinatra.unsafe-deserialization
  Marshal.load(blob)
end

post "/restore_alias" do
  # ruleid: vygl.ruby.sinatra.unsafe-deserialization
  Marshal.restore(request["blob"])
end

post "/config" do
  raw = params[:config]
  # ruleid: vygl.ruby.sinatra.unsafe-deserialization
  YAML.unsafe_load(raw)
end

post "/psych" do
  # ruleid: vygl.ruby.sinatra.unsafe-deserialization
  Psych.load(params[:doc])
end

post "/oj" do
  body = request.params["payload"]
  # ruleid: vygl.ruby.sinatra.unsafe-deserialization
  Oj.load(body)
end

post "/oj_object" do
  # ruleid: vygl.ruby.sinatra.unsafe-deserialization
  Oj.object_load(cookies[:state])
end

post "/ox" do
  # ruleid: vygl.ruby.sinatra.unsafe-deserialization
  Ox.parse_obj(params[:xml])
end

post "/safe_yaml" do
  data = params[:data]
  # ok: vygl.ruby.sinatra.unsafe-deserialization
  YAML.safe_load(data, permitted_classes: [Symbol])
end

post "/safe_json" do
  data = params[:data]
  # ok: vygl.ruby.sinatra.unsafe-deserialization
  JSON.parse(data)
end
