class Courier < ApplicationRecord
  # ruleid: vygl.ruby.rails.validation-regex-anchors
  validates :callsign, format: { with: /^[A-Z]{2}\d{3}$/ }

  # ruleid: vygl.ruby.rails.validation-regex-anchors
  validates :plate, presence: true, format: { with: /\A[A-Z0-9 ]{4,9}$/, message: "looks wrong" }

  # ruleid: vygl.ruby.rails.validation-regex-anchors
  validates_format_of :depot_code, with: /^(north|south)-\d+\Z/i

  # ok: vygl.ruby.rails.validation-regex-anchors
  validates :badge, format: { with: /\A[A-Z]{2}\d{3}\z/ }

  # ok: vygl.ruby.rails.validation-regex-anchors
  validates_format_of :route_slug, with: /\A[a-z]+(-[a-z]+)*\z/

  # ok: vygl.ruby.rails.validation-regex-anchors
  validates :shift_note, length: { maximum: 280 }

  def tidy_phone
    # ok: vygl.ruby.rails.validation-regex-anchors
    self.phone = phone.to_s.gsub(/^\s+|\s+$/, "")
  end
end
