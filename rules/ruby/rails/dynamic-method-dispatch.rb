class DispatchController < ApplicationController
  def call_action
    action = params[:action_name]
    # ruleid: vygl.ruby.rails.dynamic-method-dispatch
    @service.send(action)
  end

  def public_call
    m = params[:method]
    # ruleid: vygl.ruby.rails.dynamic-method-dispatch
    record.public_send(m)
  end

  def build_model
    klass = params[:type]
    # ruleid: vygl.ruby.rails.dynamic-method-dispatch
    model = klass.constantize
    model.new
  end

  def build_model_safe_const
    name = params[:type]
    # ruleid: vygl.ruby.rails.dynamic-method-dispatch
    name.safe_constantize
  end

  def safe_allowlist
    attr = params[:field] == "email" ? :email : :name
    # ok: vygl.ruby.rails.dynamic-method-dispatch
    record.public_send(attr)
  end

  def safe_fixed
    # ok: vygl.ruby.rails.dynamic-method-dispatch
    "User".constantize
  end
end
