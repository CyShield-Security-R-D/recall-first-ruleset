package handlers

import (
	"net/http"

	"github.com/gofiber/fiber/v2"
)

func setLang(c *fiber.Ctx) error {
	lang := c.Query("lang")
	// ruleid: vygl.go.fiber.header-injection
	c.Set("Content-Language", lang)
	return c.SendStatus(204)
}

func setDisposition(c *fiber.Ctx) error {
	fname := c.FormValue("filename")
	// ruleid: vygl.go.fiber.header-injection
	c.Append("Content-Disposition", "attachment; filename="+fname)
	return c.SendStatus(200)
}

func setTrace(c *fiber.Ctx) error {
	tid := c.Get("X-Trace-Id")
	// ruleid: vygl.go.fiber.header-injection
	c.Response().Header.Set("X-Trace-Id", tid)
	return c.SendStatus(204)
}

var langAllow = map[string]string{"en": "en", "fr": "fr"}

func setLangSafe(c *fiber.Ctx) error {
	key := c.Query("lang")
	// ok: vygl.go.fiber.header-injection
	c.Set("Content-Language", langAllow[key])
	return c.SendStatus(204)
}

// Non-fiber handler: mimics minio (r *http.Request, w http.ResponseWriter).
// $C here is r.Header / w.Header(), NOT a *fiber.Ctx, so the rule must not fire.
func proxyHeader(w http.ResponseWriter, r *http.Request) {
	algo := r.Header.Get("X-Custom-Algorithm")
	// ok: vygl.go.fiber.header-injection
	w.Header().Set("X-Custom-Algorithm", algo)
}

// Non-fiber custom Context with Query/Get methods (header-injection shape),
// but the receiver is not *fiber.Ctx, so the rule must not fire.
type Context struct{ w http.ResponseWriter }

func (ctx *Context) Query(k string) string { return "" }
func (ctx *Context) Set(k, v string)       { ctx.w.Header().Set(k, v) }

func handler(ctx *Context) {
	h := ctx.Query("x")
	// ok: vygl.go.fiber.header-injection
	ctx.Set("X", h)
}

// A Set method on a cache used inside a fiber handler is not a response header write.
type kvCache interface{ Set(k, v string) }

var recent kvCache

func rememberSearch(c *fiber.Ctx) error {
	q := c.Query("q")
	// ok: vygl.go.fiber.header-injection
	recent.Set("last_query", q)
	return c.SendStatus(204)
}
