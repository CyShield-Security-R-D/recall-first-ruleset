# Path traversal via user-controlled file paths — Ruby stdlib sinks.
require "fileutils"
require "pathname"
require "open-uri"

class FileController
  STORAGE = "/var/app/storage".freeze

  # --- File class ---
  def f_read(params)
    name = params[:file]
    # ruleid: vygl.ruby.ruby-stdlib.path-traversal
    File.read("#{STORAGE}/#{name}")
  end

  def f_open(params)
    path = params.fetch(:path)
    # ruleid: vygl.ruby.ruby-stdlib.path-traversal
    File.open(path) { |f| f.read }
  end

  def f_write(params)
    name = params[:name]
    # ruleid: vygl.ruby.ruby-stdlib.path-traversal
    File.write("#{STORAGE}/#{name}", params[:body])
  end

  def f_binread(params)
    p = params[:p]
    # ruleid: vygl.ruby.ruby-stdlib.path-traversal
    File.binread(p)
  end

  def f_readlines(params)
    p = params.dig(:nested, :p)
    # ruleid: vygl.ruby.ruby-stdlib.path-traversal
    File.readlines(p)
  end

  def f_foreach(params)
    p = params[:p]
    # ruleid: vygl.ruby.ruby-stdlib.path-traversal
    File.foreach(p) { |l| puts l }
  end

  def f_delete(params)
    # ruleid: vygl.ruby.ruby-stdlib.path-traversal
    File.delete(params[:target])
  end

  def f_rename(params)
    # ruleid: vygl.ruby.ruby-stdlib.path-traversal
    File.rename(params[:from], "/tmp/x")
  end

  def f_new(params)
    # ruleid: vygl.ruby.ruby-stdlib.path-traversal
    File.new(params[:path])
  end

  # --- Kernel / IO open-family ---
  def kernel_open(params)
    name = params[:cmd]
    # ruleid: vygl.ruby.ruby-stdlib.path-traversal
    open(name).read
  end

  def io_read
    log = ENV["LOG_PATH"]
    # ruleid: vygl.ruby.ruby-stdlib.path-traversal
    IO.read(log)
  end

  def io_foreach(params)
    # ruleid: vygl.ruby.ruby-stdlib.path-traversal
    IO.foreach(params[:f])
  end

  def io_binwrite(params)
    # ruleid: vygl.ruby.ruby-stdlib.path-traversal
    IO.binwrite(params[:f], "data")
  end

  def uri_open(params)
    # ruleid: vygl.ruby.ruby-stdlib.path-traversal
    URI.open(params[:src]).read
  end

  # --- FileUtils ---
  def fu_rm(params)
    target = params[:target]
    # ruleid: vygl.ruby.ruby-stdlib.path-traversal
    FileUtils.rm(target)
  end

  def fu_cp_r(params)
    # ruleid: vygl.ruby.ruby-stdlib.path-traversal
    FileUtils.cp_r(params[:src], "/dest")
  end

  def fu_mv(params)
    # ruleid: vygl.ruby.ruby-stdlib.path-traversal
    FileUtils.mv(params[:src], "/dest")
  end

  def fu_mkdir_p(params)
    # ruleid: vygl.ruby.ruby-stdlib.path-traversal
    FileUtils.mkdir_p(params[:dir])
  end

  # --- Dir ---
  def dir_glob(params)
    # ruleid: vygl.ruby.ruby-stdlib.path-traversal
    Dir.glob(params[:pat])
  end

  def dir_bracket(params)
    pat = params[:pat]
    # ruleid: vygl.ruby.ruby-stdlib.path-traversal
    Dir[pat]
  end

  def dir_entries(params)
    # ruleid: vygl.ruby.ruby-stdlib.path-traversal
    Dir.entries(params[:d])
  end

  def dir_chdir(params)
    # ruleid: vygl.ruby.ruby-stdlib.path-traversal
    Dir.chdir(params[:d])
  end

  # --- Pathname ---
  def pn_new(params)
    # ruleid: vygl.ruby.ruby-stdlib.path-traversal
    Pathname.new(params[:p])
  end

  def pn_read(params)
    pn = params[:p]
    # ruleid: vygl.ruby.ruby-stdlib.path-traversal
    pn.read
  end

  def pn_delete(params)
    pn = params[:p]
    # ruleid: vygl.ruby.ruby-stdlib.path-traversal
    pn.unlink
  end

  def pn_binread(params)
    pn = params[:p]
    # ruleid: vygl.ruby.ruby-stdlib.path-traversal
    pn.binread
  end

  # --- Other sources ---
  def from_argv
    f = ARGV[0]
    # ruleid: vygl.ruby.ruby-stdlib.path-traversal
    File.read(f)
  end

  def from_gets
    line = gets
    # ruleid: vygl.ruby.ruby-stdlib.path-traversal
    File.open(line)
  end

  # Safe: basename strips directory components before joining to a fixed base.
  def safe_basename(params)
    name = File.basename(params[:file])
    # ok: vygl.ruby.ruby-stdlib.path-traversal
    File.read(File.join(STORAGE, name))
  end

  # Safe: constant path.
  def safe_constant
    # ok: vygl.ruby.ruby-stdlib.path-traversal
    File.read("/etc/app/config.yml")
  end
end

def ruby_stdlib_path_traversal_contained_read(base)
  full = File.expand_path(params[:file], base)
  raise ArgumentError, "outside base" unless full.start_with?(base + File::SEPARATOR)
  # ok: vygl.ruby.ruby-stdlib.path-traversal
  File.read(full)
end

def ruby_stdlib_path_traversal_contained_read_block_guard(base)
  full = File.expand_path(params[:file], base)
  unless full.start_with?(base + File::SEPARATOR)
    logger.warn("path escape attempt")
    return nil
  end
  # ok: vygl.ruby.ruby-stdlib.path-traversal
  File.read(full)
end

def ruby_stdlib_path_traversal_prefix_test_without_expand(base)
  # File.join does not resolve '..'; the prefix test proves nothing
  full = File.join(base, params[:file])
  raise ArgumentError, "outside base" unless full.start_with?(base)
  # ruleid: vygl.ruby.ruby-stdlib.path-traversal
  File.read(full)
end

def ruby_stdlib_path_traversal_expand_without_exit(base)
  full = File.expand_path(params[:file], base)
  logger.warn("path escape attempt") unless full.start_with?(base)
  # ruleid: vygl.ruby.ruby-stdlib.path-traversal
  File.read(full)
end

def ruby_stdlib_path_traversal_receiver_is_the_path(cache, response)
  # the tainted value is an argument of an unrelated object's delete / write, not a path
  # ok: vygl.ruby.ruby-stdlib.path-traversal
  cache.delete(params[:key])

  # ok: vygl.ruby.ruby-stdlib.path-traversal
  response.write(params[:message])

  # the Pathname receiver was built from request data
  dir = Pathname.new("/srv/data")
  # ruleid: vygl.ruby.ruby-stdlib.path-traversal
  dir.join(params[:name]).read

  # ruleid: vygl.ruby.ruby-stdlib.path-traversal
  (dir + params[:name]).delete
end
