class PreviewController < ApplicationController
  def show
    tmpl = params[:template]
    # ruleid: vygl.ruby.rails.render-inline-template-injection
    render inline: tmpl
  end

  def greeting
    # ruleid: vygl.ruby.rails.render-inline-template-injection
    render inline: "Hello #{params[:name]}", layout: false
  end

  def erb_eval
    src = params[:src]
    # ruleid: vygl.ruby.rails.render-inline-template-injection
    output = ERB.new(src).result(binding)
    render plain: output
  end

  def safe_template
    # ok: vygl.ruby.rails.render-inline-template-injection
    render :show, locals: { name: params[:name] }
  end

  def safe_static_inline
    # ok: vygl.ruby.rails.render-inline-template-injection
    render inline: "<h1>Static</h1>"
  end
end
