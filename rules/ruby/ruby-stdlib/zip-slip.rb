# Zip Slip — archive entry name flows into an extraction path.
require "zip"
require "fileutils"

DEST = "/var/app/extracted".freeze

def extract_open(zip_path)
  Zip::File.open(zip_path) do |zip|
    zip.each do |entry|
      name = entry.name
      # ruleid: vygl.ruby.ruby-stdlib.zip-slip
      File.open(File.join(DEST, name), "wb") { |f| f.write(entry.get_input_stream.read) }
    end
  end
end

def extract_write(zip)
  zip.entries.each do |entry|
    # ruleid: vygl.ruby.ruby-stdlib.zip-slip
    File.write(File.join(DEST, entry.name), entry.get_input_stream.read)
  end
end

def extract_helper(zip)
  zip.each do |entry|
    dest = File.join(DEST, entry.name)
    # ruleid: vygl.ruby.ruby-stdlib.zip-slip
    entry.extract(dest)
  end
end

def extract_mkdir(zip)
  zip.each do |entry|
    # ruleid: vygl.ruby.ruby-stdlib.zip-slip
    FileUtils.mkdir_p(File.join(DEST, entry.name))
  end
end

# Safe: basename strips any directory traversal from the entry name.
def extract_safe(zip)
  zip.each do |entry|
    safe = File.basename(entry.name)
    # ok: vygl.ruby.ruby-stdlib.zip-slip
    File.write(File.join(DEST, safe), entry.get_input_stream.read)
  end
end

def ruby_stdlib_zip_slip_contained_extract(zip, dest)
  zip.each do |entry|
    target = File.expand_path(entry.name, dest)
    raise SecurityError, "entry escapes destination" unless target.start_with?(dest + File::SEPARATOR)
    # ok: vygl.ruby.ruby-stdlib.zip-slip
    File.open(target, "wb") { |f| f.write(entry.get_input_stream.read) }
  end
end

def ruby_stdlib_zip_slip_prefix_test_without_expand(zip, dest)
  zip.each do |entry|
    # File.join does not resolve '..'; the prefix test proves nothing
    target = File.join(dest, entry.name)
    raise SecurityError, "entry escapes destination" unless target.start_with?(dest)
    # ruleid: vygl.ruby.ruby-stdlib.zip-slip
    File.open(target, "wb") { |f| f.write(entry.get_input_stream.read) }
  end
end
