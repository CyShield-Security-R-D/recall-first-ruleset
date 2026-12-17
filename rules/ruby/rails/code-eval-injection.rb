class CalcController < ApplicationController
  def compute
    expr = params[:expr]
    # ruleid: vygl.ruby.rails.code-eval-injection
    result = eval(expr)
    render plain: result
  end

  def patch
    code = params[:code]
    # ruleid: vygl.ruby.rails.code-eval-injection
    User.class_eval(code)
  end

  def run_on
    snippet = params[:snippet]
    # ruleid: vygl.ruby.rails.code-eval-injection
    obj.instance_eval(snippet)
  end

  def safe_lookup
    ops = { "add" => ->(a, b) { a + b }, "sub" => ->(a, b) { a - b } }
    op = ops.fetch(params[:op], ops["add"])
    # ok: vygl.ruby.rails.code-eval-injection
    op.call(1, 2)
  end

  def safe_static_eval
    # ok: vygl.ruby.rails.code-eval-injection
    eval("1 + 1")
  end
end
