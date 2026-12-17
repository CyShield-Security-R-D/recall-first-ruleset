require "sinatra"

class App < Sinatra::Base
  before do
    # ruleid: vygl.ruby.sinatra.permissive-cors
    headers["Access-Control-Allow-Origin"] = "*"
  end

  get "/api/data" do
    # ruleid: vygl.ruby.sinatra.permissive-cors
    response.headers["Access-Control-Allow-Origin"] = "*"
    "{}"
  end

  get "/api/reflect" do
    # ruleid: vygl.ruby.sinatra.permissive-cors
    headers["Access-Control-Allow-Origin"] = request.env["HTTP_ORIGIN"]
    "{}"
  end

  get "/api/safe" do
    # ok: vygl.ruby.sinatra.permissive-cors
    headers["Access-Control-Allow-Origin"] = "https://app.example.com"
    "{}"
  end
end
