require "sinatra"

class App < Sinatra::Base
  configure :production do
    # ruleid: vygl.ruby.sinatra.verbose-errors-enabled
    enable :show_exceptions

    # ruleid: vygl.ruby.sinatra.verbose-errors-enabled
    set :dump_errors, true

    # ruleid: vygl.ruby.sinatra.verbose-errors-enabled
    set :raise_errors, true
  end

  configure :production do
    # ok: vygl.ruby.sinatra.verbose-errors-enabled
    set :show_exceptions, false

    # ok: vygl.ruby.sinatra.verbose-errors-enabled
    disable :dump_errors
  end
end
