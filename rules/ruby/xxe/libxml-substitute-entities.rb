require "libxml"

module FeedImport
  def self.configure_legacy_parser!(expand)
    # ruleid: vygl.ruby.xxe.libxml-substitute-entities
    LibXML::XML.default_substitute_entities = true if expand
    LibXML::XML.default_keep_blanks = false
  end

  def self.parse_partner_feed(payload)
    # ruleid: vygl.ruby.xxe.libxml-substitute-entities
    previous, XML.default_substitute_entities = XML.default_substitute_entities, true
    XML::Parser.string(payload).parse
  ensure
    restore_entities(previous)
  end

  def self.parse_with_parser_flag(payload)
    # ruleid: vygl.ruby.xxe.libxml-substitute-entities
    XML::Parser.default_substitute_entities = true unless payload.frozen?
    XML::Parser.string(payload).parse
  end

  def self.configure_hardened_parser!
    # ok: vygl.ruby.xxe.libxml-substitute-entities
    ::LibXML::XML.default_substitute_entities = false
    # ok: vygl.ruby.xxe.libxml-substitute-entities
    ::LibXML::XML.default_load_external_dtd = false
  end

  def self.parse_untrusted(payload)
    # ok: vygl.ruby.xxe.libxml-substitute-entities
    XML::Parser.string(payload, options: XML::Parser::Options::NONET).parse
  end
end
