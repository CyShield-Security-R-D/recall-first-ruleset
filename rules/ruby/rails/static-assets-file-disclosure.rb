Gallery::Application.configure do
  # ruleid: vygl.ruby.rails.static-assets-file-disclosure
  config.serve_static_assets = true # rails 3 era setting
  config.assets.compile = false
end

# ruleid: vygl.ruby.rails.static-assets-file-disclosure
Gallery::Application.config.serve_static_files = true

Rails.application.configure do |app|
  # ruleid: vygl.ruby.rails.static-assets-file-disclosure
  app.config.public_file_server.enabled = true
end

Rails.application.configure do
  # ok: vygl.ruby.rails.static-assets-file-disclosure
  config.public_file_server.enabled = ENV["GALLERY_SERVE_PUBLIC"].present?
  # ok: vygl.ruby.rails.static-assets-file-disclosure
  config.public_file_server.headers = { "Cache-Control" => "public, max-age=3600" }
end

# ok: vygl.ruby.rails.static-assets-file-disclosure
Gallery::Application.config.serve_static_files = false
