package handlers

import (
	"fmt"
	"html/template"
	"io/ioutil"
	"os"
	"path/filepath"
	"strconv"
	"strings"

	"github.com/gofiber/fiber/v2"
)

func sendFile(c *fiber.Ctx) error {
	name := c.Query("file")
	// ruleid: vygl.go.fiber.path-traversal
	return c.SendFile("./public/" + name)
}

func download(c *fiber.Ctx) error {
	doc := c.Params("doc")
	// ruleid: vygl.go.fiber.path-traversal
	return c.Download(filepath.Join("/var/docs", doc), "report.pdf")
}

func readAttachment(c *fiber.Ctx) error {
	p := c.Query("path")
	// ruleid: vygl.go.fiber.path-traversal
	data, err := os.ReadFile("/srv/" + p)
	if err != nil {
		return err
	}
	return c.Send(data)
}

func writeByForm(c *fiber.Ctx) error {
	name := c.FormValue("dest")
	// ruleid: vygl.go.fiber.path-traversal
	return os.WriteFile("/var/uploads/"+name, []byte("x"), 0644)
}

func createByCookie(c *fiber.Ctx) error {
	name := c.Cookies("dir")
	// ruleid: vygl.go.fiber.path-traversal
	f, err := os.Create("/var/uploads/" + name)
	if f != nil {
		f.Close()
	}
	return err
}

func removeByQuery(c *fiber.Ctx) error {
	name := c.Query("target")
	// ruleid: vygl.go.fiber.path-traversal
	return os.Remove("/var/data/" + name)
}

func mkdirByQuery(c *fiber.Ctx) error {
	name := c.Query("dir")
	// ruleid: vygl.go.fiber.path-traversal
	return os.Mkdir("/var/uploads/"+name, 0755)
}

func statByQuery(c *fiber.Ctx) error {
	name := c.Query("file")
	// ruleid: vygl.go.fiber.path-traversal
	_, err := os.Stat("/var/data/" + name)
	return err
}

func templateByQuery(c *fiber.Ctx) error {
	name := c.Query("tmpl")
	// ruleid: vygl.go.fiber.path-traversal
	tmpl, _ := template.ParseFiles("/templates/" + name)
	_ = tmpl
	return nil
}

func ioutilWriteByHeader(c *fiber.Ctx) error {
	name := c.Get("X-File")
	// ruleid: vygl.go.fiber.path-traversal
	return ioutil.WriteFile("/var/uploads/"+name, []byte("x"), 0644)
}

var allowedFiles = map[string]string{"manual": "manual.pdf", "tos": "tos.pdf"}

func sendFileSafe(c *fiber.Ctx) error {
	key := c.Query("file")
	// ok: vygl.go.fiber.path-traversal
	return c.SendFile("./public/" + allowedFiles[key])
}

func readPage(c *fiber.Ctx) error {
	n, _ := strconv.Atoi(c.Query("page"))
	// ok: vygl.go.fiber.path-traversal
	data, err := os.ReadFile(fmt.Sprintf("/srv/pages/%d.html", n))
	if err != nil {
		return err
	}
	return c.Send(data)
}

func sendBaseName(c *fiber.Ctx) error {
	name := c.Query("file")
	// ok: vygl.go.fiber.path-traversal
	return c.SendFile("./public/" + filepath.Base(name))
}

// Same-shaped method call on a non-request value: must NOT be a taint source.
type blobStore struct{}

func (s *blobStore) Get(k string) string { return k }

func drainBlobs(s *blobStore) error {
	name := s.Get("blob")
	// ok: vygl.go.fiber.path-traversal
	_, err := os.Stat("/var/data/" + name)
	return err
}

// Names containing ".." are rejected before the join.
func downloadChecked(c *fiber.Ctx) error {
	doc := c.Params("doc")
	if strings.Contains(doc, "..") {
		return fiber.ErrBadRequest
	}
	// ok: vygl.go.fiber.path-traversal
	return c.Download(filepath.Join("/var/docs", doc), "report.pdf")
}

// A check that only logs does not stop the flow.
func downloadLogged(c *fiber.Ctx) error {
	doc := c.Params("doc")
	if strings.Contains(doc, "..") {
		fmt.Println("suspicious", doc)
	}
	// ruleid: vygl.go.fiber.path-traversal
	return c.Download(filepath.Join("/var/docs", doc), "report.pdf")
}

// A named path validator in the if-with-init form rejects before the file access.
func ensureWithinRoot(root, p string) error { return nil }

func downloadValidated(c *fiber.Ctx) error {
	doc := c.Params("doc")
	if err := ensureWithinRoot("/var/docs", doc); err != nil {
		return fiber.ErrBadRequest
	}
	// ok: vygl.go.fiber.path-traversal
	return c.Download(filepath.Join("/var/docs", doc), "report.pdf")
}

// A negated boolean path validator that rejects is the commonest Go guard idiom.
func isValidFilePath(p string) bool { return false }

// Safe: rejected unless the path validator accepts the value.
func downloadValidatedNegated(c *fiber.Ctx) error {
	doc := c.Params("doc")
	if !isValidFilePath(doc) {
		return fiber.ErrBadRequest
	}
	// ok: vygl.go.fiber.path-traversal
	return c.Download(filepath.Join("/var/docs", doc), "report.pdf")
}

// A generic validator whose name says nothing about paths is not trusted.
func validate(v any) error { return nil }

// Tainted: struct/field validation does not constrain "../".
func downloadValidatedGeneric(c *fiber.Ctx) error {
	doc := c.Params("doc")
	if err := validate(doc); err != nil {
		return fiber.ErrBadRequest
	}
	// ruleid: vygl.go.fiber.path-traversal
	return c.Download(filepath.Join("/var/docs", doc), "report.pdf")
}
