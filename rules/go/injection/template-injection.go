// License: Apache 2.0 (c) gosec
// Modified for vygl-rules: test annotations changed.
// source: https://github.com/securego/gosec/blob/master/testutils/source.go
// hash: bfb0f42

package main

import (
	"html/template"
	"os"
)

const tmpl = ""

func foo1() {
	t := template.Must(template.New("ex").Parse(tmpl))
	v := map[string]interface{}{
		"Title": "Test <b>World</b>",
		// ok: vygl.go.injection.template-injection
		"Body":  template.HTML("<script>alert(1)</script>"),
	}
	t.Execute(os.Stdout, v)
}

func foo2(a string) {
	t := template.Must(template.New("ex").Parse(tmpl))
	v := map[string]interface{}{
		"Title": "Test <b>World</b>",
		// ruleid: vygl.go.injection.template-injection
		"Body":  template.HTML(a),
	}
	t.Execute(os.Stdout, v)
}

func foo3(a string) {
	t := template.Must(template.New("ex").Parse(tmpl))
	v := map[string]interface{}{
		"Title": "Test <b>World</b>",
		// ruleid: vygl.go.injection.template-injection
		"Body":  template.JS(a),
	}
	t.Execute(os.Stdout, v)
}

func foo4(a string) {
	t := template.Must(template.New("ex").Parse(tmpl))
	v := map[string]interface{}{
		"Title": "Test <b>World</b>",
		// ruleid: vygl.go.injection.template-injection
		"Body":  template.URL(a),
	}
	t.Execute(os.Stdout, v)
}
