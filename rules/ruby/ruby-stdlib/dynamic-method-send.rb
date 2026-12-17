# Unsafe reflection: attacker-controlled method name in send/public_send.

class Controller
  def initialize(model)
    @model = model
  end

  def invoke(params)
    action = params[:action]
    # ruleid: vygl.ruby.ruby-stdlib.dynamic-method-send
    @model.send(action)
  end

  def invoke_with_args(params)
    method = params.fetch(:method)
    # ruleid: vygl.ruby.ruby-stdlib.dynamic-method-send
    @model.public_send(method, params[:value])
  end

  def env_hook
    m = ENV["CALLBACK"]
    # ruleid: vygl.ruby.ruby-stdlib.dynamic-method-send
    @model.__send__(m)
  end

  # Safe: method name resolved to a fixed literal symbol via a case dispatch.
  def safe_allowlist(params)
    action = params[:action]
    method =
      case action
      when "index" then :index
      when "show" then :show
      else :noop
      end
    # ok: vygl.ruby.ruby-stdlib.dynamic-method-send
    @model.send(method)
  end

  # Safe: literal method name.
  def safe_literal
    # ok: vygl.ruby.ruby-stdlib.dynamic-method-send
    @model.send(:refresh)
  end
end
