class ThroughputMeter
  def broken_average(samples)
    # ruleid: vygl.ruby.ruby-stdlib.divide-by-zero
    samples.sum / 0
  end

  def broken_ratio(delivered)
    attempts = 0
    # ruleid: vygl.ruby.ruby-stdlib.divide-by-zero
    delivered / attempts
  end

  def broken_percent(done)
    # ruleid: vygl.ruby.ruby-stdlib.divide-by-zero
    pct = (done * 100) / 0
    pct.round
  end

  def average(samples)
    # ok: vygl.ruby.ruby-stdlib.divide-by-zero
    samples.sum / samples.size
  end

  def float_ceiling(elapsed)
    # ok: vygl.ruby.ruby-stdlib.divide-by-zero
    elapsed / 0.0
  end

  def literal_infinity
    # ok: vygl.ruby.ruby-stdlib.divide-by-zero
    1.0 / 0
  end

  def halves(batch_count)
    window = 2
    # ok: vygl.ruby.ruby-stdlib.divide-by-zero
    batch_count / window
  end
end
