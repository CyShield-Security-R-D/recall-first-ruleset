class GlossaryController < ApplicationController
  WORD_SHAPE = /\A[a-z][a-z\-]{1,40}\z/

  def lookup
    # ruleid: vygl.ruby.rails.regex-dos
    matcher = Regexp.new(params[:term])
    @entries = Glossary.all.select { |e| matcher.match?(e.headword) }
  end

  def highlight
    needle = cookies[:last_search]
    # ruleid: vygl.ruby.rails.regex-dos
    @marked = @entry.body.gsub(/#{needle}/) { |hit| "<mark>#{hit}</mark>" }
  end

  def bulk
    alternatives = []
    alternatives << request.headers["X-Glossary-Filter"]
    # ruleid: vygl.ruby.rails.regex-dos
    combined = Regexp.union(alternatives)
    render json: Glossary.pluck(:headword).grep(combined)
  end

  def literal_lookup
    # ok: vygl.ruby.rails.regex-dos
    matcher = Regexp.new(Regexp.escape(params[:term]))
    @entries = Glossary.all.select { |e| matcher.match?(e.headword) }
  end

  def validate
    # ok: vygl.ruby.rails.regex-dos
    head(WORD_SHAPE.match?(params[:term]) ? :ok : :unprocessable_entity)
  end

  def prefix
    # ok: vygl.ruby.rails.regex-dos
    anchored = Regexp.compile("\\A(?:un|re|de)")
    render json: Glossary.pluck(:headword).grep(anchored)
  end
end
