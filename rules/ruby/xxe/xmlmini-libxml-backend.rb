# XML handling for the catalogue import service.

# ruleid: vygl.ruby.xxe.xmlmini-libxml-backend
ActiveSupport::XmlMini.backend = "LibXML" if defined?(LibXML)

module CatalogueImport
  def self.use_streaming_parser!(large_feed)
    # ruleid: vygl.ruby.xxe.xmlmini-libxml-backend
    ActiveSupport::XmlMini.backend = "LibXMLSAX" if large_feed
  end

  def self.use_fast_parser!
    # ruleid: vygl.ruby.xxe.xmlmini-libxml-backend
    previous, XmlMini.backend = XmlMini.backend, "LibXML"
    previous
  end

  def self.use_default_parser!
    # ok: vygl.ruby.xxe.xmlmini-libxml-backend
    ActiveSupport::XmlMini.backend = "REXML" unless Rails.env.test?
  end

  def self.use_nokogiri!
    # ok: vygl.ruby.xxe.xmlmini-libxml-backend
    ActiveSupport::XmlMini.backend = "NokogiriSAX"
  end

  def self.backend_name
    # ok: vygl.ruby.xxe.xmlmini-libxml-backend
    ActiveSupport::XmlMini.backend.name
  end
end
