require "sinatra"
require "fileutils"

get "/download" do
  file = params[:file]
  # ruleid: vygl.ruby.sinatra.path-traversal
  send_file("/var/data/#{file}")
end

get "/raw" do
  name = params[:name]
  # ruleid: vygl.ruby.sinatra.path-traversal
  File.read("/srv/uploads/" + name)
end

get "/open" do
  path = request.params["path"]
  # ruleid: vygl.ruby.sinatra.path-traversal
  File.open(path).read
end

get "/binread" do
  name = params.fetch(:name)
  # ruleid: vygl.ruby.sinatra.path-traversal
  File.binread("/srv/#{name}")
end

get "/lines" do
  log = params[:log]
  # ruleid: vygl.ruby.sinatra.path-traversal
  IO.read("/logs/#{log}")
end

get "/kernel_open" do
  src = params[:src]
  # ruleid: vygl.ruby.sinatra.path-traversal
  open(src).read
end

get "/glob" do
  pat = params[:pat]
  # ruleid: vygl.ruby.sinatra.path-traversal
  Dir.glob("/data/#{pat}")
end

get "/delete" do
  # ruleid: vygl.ruby.sinatra.path-traversal
  File.delete(params[:target])
end

get "/copy" do
  src = request.env["HTTP_X_SRC"]
  # ruleid: vygl.ruby.sinatra.path-traversal
  FileUtils.cp(src, "/dest")
end

get "/cookie" do
  name = request.cookies["doc"]
  # ruleid: vygl.ruby.sinatra.path-traversal
  send_file("/var/data/#{name}")
end

get "/safe_basename" do
  file = params[:file]
  name = File.basename(file)
  # ok: vygl.ruby.sinatra.path-traversal
  send_file(File.join("/var/data", name))
end

get "/safe_static" do
  # ok: vygl.ruby.sinatra.path-traversal
  send_file("/var/data/readme.txt")
end

def sinatra_path_traversal_contained_read(base)
  full = File.expand_path(params[:file], base)
  raise ArgumentError, "outside base" unless full.start_with?(base + File::SEPARATOR)
  # ok: vygl.ruby.sinatra.path-traversal
  File.read(full)
end

def sinatra_path_traversal_contained_read_block_guard(base)
  full = File.expand_path(params[:file], base)
  unless full.start_with?(base + File::SEPARATOR)
    logger.warn("path escape attempt")
    return nil
  end
  # ok: vygl.ruby.sinatra.path-traversal
  File.read(full)
end

def sinatra_path_traversal_prefix_test_without_expand(base)
  # File.join does not resolve '..'; the prefix test proves nothing
  full = File.join(base, params[:file])
  raise ArgumentError, "outside base" unless full.start_with?(base)
  # ruleid: vygl.ruby.sinatra.path-traversal
  File.read(full)
end

def sinatra_path_traversal_expand_without_exit(base)
  full = File.expand_path(params[:file], base)
  logger.warn("path escape attempt") unless full.start_with?(base)
  # ruleid: vygl.ruby.sinatra.path-traversal
  File.read(full)
end
