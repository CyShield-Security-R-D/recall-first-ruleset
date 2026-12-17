require "fileutils"

class DownloadsController < ApplicationController
  def send_file_var
    name = params[:filename]
    # ruleid: vygl.ruby.rails.path-traversal
    send_file("/var/app/files/#{name}")
  end

  def send_data_var
    path = params[:path]
    # ruleid: vygl.ruby.rails.path-traversal
    send_data(File.read(path), filename: "out")
  end

  def render_file
    tpl = params[:tpl]
    # ruleid: vygl.ruby.rails.path-traversal
    render file: tpl
  end

  def render_template
    name = params[:view]
    # ruleid: vygl.ruby.rails.path-traversal
    render template: name, layout: false
  end

  def read_doc
    path = params[:path]
    # ruleid: vygl.ruby.rails.path-traversal
    contents = File.read(path)
    render plain: contents
  end

  def open_doc
    f = params[:file]
    # ruleid: vygl.ruby.rails.path-traversal
    File.open(Rails.root.join("uploads", f))
  end

  def binread_doc
    f = params.fetch(:file)
    # ruleid: vygl.ruby.rails.path-traversal
    File.binread("/data/#{f}")
  end

  def io_read
    # ruleid: vygl.ruby.rails.path-traversal
    IO.read(params[:path])
  end

  def kernel_open
    src = params[:src]
    # ruleid: vygl.ruby.rails.path-traversal
    open(src).read
  end

  def dir_glob
    pat = params[:pat]
    # ruleid: vygl.ruby.rails.path-traversal
    Dir.glob("/data/#{pat}")
  end

  def delete_doc
    # ruleid: vygl.ruby.rails.path-traversal
    File.delete(params[:target])
  end

  def fileutils_cp
    src = params.dig(:upload, :path)
    # ruleid: vygl.ruby.rails.path-traversal
    FileUtils.cp(src, "/dest")
  end

  def from_cookie
    name = cookies[:doc]
    # ruleid: vygl.ruby.rails.path-traversal
    send_file("/var/app/files/#{name}")
  end

  def from_header
    name = request.headers["X-File"]
    # ruleid: vygl.ruby.rails.path-traversal
    File.read("/data/#{name}")
  end

  def safe_allowlist
    file = params[:doc] == "privacy" ? "privacy.pdf" : "terms.pdf"
    # ok: vygl.ruby.rails.path-traversal
    send_file(Rails.root.join("docs", file))
  end

  def safe_static
    # ok: vygl.ruby.rails.path-traversal
    send_file(Rails.root.join("public", "robots.txt"))
  end

  def safe_basename
    name = File.basename(params[:file])
    # ok: vygl.ruby.rails.path-traversal
    File.read(File.join("/data", name))
  end
end

def rails_path_traversal_contained_read(base)
  full = File.expand_path(params[:file], base)
  raise ArgumentError, "outside base" unless full.start_with?(base + File::SEPARATOR)
  # ok: vygl.ruby.rails.path-traversal
  File.read(full)
end

def rails_path_traversal_contained_read_block_guard(base)
  full = File.expand_path(params[:file], base)
  unless full.start_with?(base + File::SEPARATOR)
    logger.warn("path escape attempt")
    return nil
  end
  # ok: vygl.ruby.rails.path-traversal
  File.read(full)
end

def rails_path_traversal_prefix_test_without_expand(base)
  # File.join does not resolve '..'; the prefix test proves nothing
  full = File.join(base, params[:file])
  raise ArgumentError, "outside base" unless full.start_with?(base)
  # ruleid: vygl.ruby.rails.path-traversal
  File.read(full)
end

def rails_path_traversal_expand_without_exit(base)
  full = File.expand_path(params[:file], base)
  logger.warn("path escape attempt") unless full.start_with?(base)
  # ruleid: vygl.ruby.rails.path-traversal
  File.read(full)
end
