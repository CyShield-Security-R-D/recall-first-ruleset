# Code injection via dynamic Ruby evaluation.

class Calculator
  def evaluate(params)
    expr = params[:expr]
    # ruleid: vygl.ruby.ruby-stdlib.code-injection-eval
    eval(expr)
  end

  def run_on(obj, params)
    snippet = params.fetch(:code)
    # ruleid: vygl.ruby.ruby-stdlib.code-injection-eval
    obj.instance_eval(snippet)
  end

  def define(klass, params)
    body = params[:body]
    # ruleid: vygl.ruby.ruby-stdlib.code-injection-eval
    klass.class_eval(body)
  end

  def from_env
    code = ENV["BOOT_HOOK"]
    # ruleid: vygl.ruby.ruby-stdlib.code-injection-eval
    eval(code)
  end

  # Safe: dispatch table maps known keys to fixed operations.
  def safe_dispatch(params)
    op = params[:op]
    table = { "add" => ->(a, b) { a + b }, "sub" => ->(a, b) { a - b } }
    fn = table[op]
    # ok: vygl.ruby.ruby-stdlib.code-injection-eval
    fn.call(2, 3) if fn
  end

  # Safe: constant expression.
  def safe_constant
    # ok: vygl.ruby.ruby-stdlib.code-injection-eval
    eval("1 + 1")
  end
end
