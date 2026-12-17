package feedimport

import (
	"github.com/lestrrat-go/libxml2"
	"github.com/lestrrat-go/libxml2/parser"
	"github.com/lestrrat-go/libxml2/types"
)

func loadSupplierFeed(payload []byte) (types.Document, error) {
	// ruleid: vygl.go.xxe.libxml2-parse-noent
	reader := parser.New(parser.XMLParseNoEnt)
	return reader.Parse(payload)
}

func loadCatalog(xmlText string) (types.Document, error) {
	// ruleid: vygl.go.xxe.libxml2-parse-noent
	reader := parser.New(parser.XMLParseNoBlanks, parser.XMLParseNoEnt, parser.XMLParseDTDLoad)
	return reader.ParseString(xmlText)
}

func loadOrders(xmlText string) (types.Document, error) {
	// ruleid: vygl.go.xxe.libxml2-parse-noent
	reader := parser.New(libxml2.XMLParseNoEnt)
	return reader.ParseString(xmlText)
}

func loadSupplierFeedSafely(payload []byte) (types.Document, error) {
	// ok: vygl.go.xxe.libxml2-parse-noent
	reader := parser.New()
	return reader.Parse(payload)
}

func loadCatalogOffline(xmlText string) (types.Document, error) {
	// ok: vygl.go.xxe.libxml2-parse-noent
	reader := parser.New(parser.XMLParseNoNet, parser.XMLParseNoBlanks)
	return reader.ParseString(xmlText)
}
