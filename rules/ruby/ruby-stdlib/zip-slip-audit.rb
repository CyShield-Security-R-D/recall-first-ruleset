require "zip"

def bad(taint)
  # ruleid: vygl.ruby.ruby-stdlib.zip-slip-audit
  File.open(taint)
end

def good
  # ok: vygl.ruby.ruby-stdlib.zip-slip-audit
  File.open("safe")
end
