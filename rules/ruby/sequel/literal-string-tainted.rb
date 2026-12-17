class SequelFilters
  def initialize(db)
    @db = db
  end

  def lit_interp(params)
    # ruleid: vygl.ruby.sequel.literal-string-tainted
    @db[:users].where(Sequel.lit("name = '#{params[:name]}'")).all
  end

  def lit_concat(params)
    # ruleid: vygl.ruby.sequel.literal-string-tainted
    Sequel.lit("role = '" + params[:role] + "'")
  end

  def where_string(params)
    # ruleid: vygl.ruby.sequel.literal-string-tainted
    @db[:users].where("email = '#{params[:email]}'").all
  end

  def filter_string(params)
    # ruleid: vygl.ruby.sequel.literal-string-tainted
    @db[:users].filter("active = '#{params[:active]}'").all
  end

  def order_string(params)
    # ruleid: vygl.ruby.sequel.literal-string-tainted
    @db[:users].order("#{params[:sort]} ASC").all
  end

  def having_string(params)
    # ruleid: vygl.ruby.sequel.literal-string-tainted
    @db[:users].group(:dept).having("SUM(salary) > #{params[:min]}").all
  end

  # ok: vygl.ruby.sequel.literal-string-tainted
  def safe_lit_placeholder(params)
    @db[:users].where(Sequel.lit("name = ?", params[:name])).all
  end

  # ok: vygl.ruby.sequel.literal-string-tainted
  def safe_hash(params)
    @db[:users].where(name: params[:name]).all
  end
end
