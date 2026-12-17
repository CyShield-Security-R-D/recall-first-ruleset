class WarehouseController < ApplicationController
  before_action :require_staff_login
  before_action :enforce_two_factor

  # ruleid: vygl.ruby.rails.skip-filter-except-blacklist
  skip_before_action :require_staff_login, except: [:adjust_stock, :write_off]

  # ruleid: vygl.ruby.rails.skip-filter-except-blacklist
  skip_before_action :enforce_two_factor, :except => :write_off

  # ruleid: vygl.ruby.rails.skip-filter-except-blacklist
  skip_after_action :record_audit_trail, except: :adjust_stock

  def adjust_stock; end
  def write_off; end
  def bin_locations; end
end

class LegacyPickingController < ApplicationController
  # ruleid: vygl.ruby.rails.skip-filter-except-blacklist
  skip_before_filter :require_staff_login, :except => [:confirm_pick]

  # ruleid: vygl.ruby.rails.skip-filter-except-blacklist
  skip_filter :throttle_scanner, except: :confirm_pick
end

class ShippingLabelsController < ApplicationController
  # ok: vygl.ruby.rails.skip-filter-except-blacklist
  skip_before_action :require_staff_login, only: [:carrier_status]

  # ok: vygl.ruby.rails.skip-filter-except-blacklist
  skip_after_action :record_audit_trail, :only => :carrier_status

  # ok: vygl.ruby.rails.skip-filter-except-blacklist
  before_action :enforce_two_factor, except: [:carrier_status]

  # ok: vygl.ruby.rails.skip-filter-except-blacklist
  skip_before_action :verify_authenticity_token
end
