package handlers

import (
	"html/template"
	"os"
	"os/exec"
)

// Registering exec.Command into a template makes any SSTI an RCE.
func withExec() template.FuncMap {
	return template.FuncMap{
		// ruleid: vygl.go.text-template.funcmap-dangerous-func
		"run": exec.Command,
	}
}

func withReadFile() template.FuncMap {
	return template.FuncMap{
		// ruleid: vygl.go.text-template.funcmap-dangerous-func
		"read": os.ReadFile,
	}
}

// Unescaped-HTML helper re-introduces XSS through the FuncMap.
func withRawHTML() template.FuncMap {
	return template.FuncMap{
		// ruleid: vygl.go.text-template.funcmap-dangerous-func
		"raw": func(s string) template.HTML { return template.HTML(s) },
	}
}

func safeFuncs() template.FuncMap {
	return template.FuncMap{
		// ok: vygl.go.text-template.funcmap-dangerous-func
		"safeBadge": func() template.HTML { return template.HTML("<span>ok</span>") },
	}
}
