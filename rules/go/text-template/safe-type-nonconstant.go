package handlers

import (
	"html/template"
)

func render(userBio, userScript, userLink, userColor, userAttr, userSet string) {
	// ruleid: vygl.go.text-template.safe-type-nonconstant
	_ = template.HTML(userBio)
	// ruleid: vygl.go.text-template.safe-type-nonconstant
	_ = template.JS(userScript)
	// ruleid: vygl.go.text-template.safe-type-nonconstant
	_ = template.URL(userLink)
	// ruleid: vygl.go.text-template.safe-type-nonconstant
	_ = template.CSS(userColor)
	// ruleid: vygl.go.text-template.safe-type-nonconstant
	_ = template.HTMLAttr(userAttr)
	// ruleid: vygl.go.text-template.safe-type-nonconstant
	_ = template.Srcset(userSet)
}

func static() {
	// ok: vygl.go.text-template.safe-type-nonconstant
	_ = template.HTML("<b>safe</b>")
	// ok: vygl.go.text-template.safe-type-nonconstant
	_ = template.URL("https://example.com")
}
