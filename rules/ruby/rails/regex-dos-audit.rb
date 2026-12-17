class VyglGateController < ActionController::Base; end

def bad(taint)
  # ruleid: vygl.ruby.rails.regex-dos-audit
  Regexp.new(taint)
end

def good
  # ok: vygl.ruby.rails.regex-dos-audit
  Regexp.new("safe")
end
