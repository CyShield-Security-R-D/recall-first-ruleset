package handlers

import (
	"html/template"
	"io/ioutil"
	"log"
	"net/http"
	"os"
	"path/filepath"
	"strconv"
	"strings"

	"github.com/gin-gonic/gin"
	"github.com/labstack/echo/v4"
)

// --- Gin sources ---

func ginServeFile(c *gin.Context) {
	name := c.Query("file")
	// ruleid: vygl.go.gin-echo.path-traversal
	c.File("/var/www/uploads/" + name)
}

func ginReadFile(c *gin.Context) {
	name := c.Param("name")
	// ruleid: vygl.go.gin-echo.path-traversal
	data, _ := os.ReadFile(filepath.Join("/data", name))
	_ = data
}

func ginFileAttachment(c *gin.Context) {
	name := c.DefaultQuery("file", "")
	// ruleid: vygl.go.gin-echo.path-traversal
	c.FileAttachment("/srv/docs/"+name, name)
}

func ginWriteFile(c *gin.Context) {
	name := c.PostForm("dest")
	// ruleid: vygl.go.gin-echo.path-traversal
	_ = os.WriteFile("/var/uploads/"+name, []byte("x"), 0644)
}

func ginRemoveFile(c *gin.Context) {
	name := c.Query("target")
	// ruleid: vygl.go.gin-echo.path-traversal
	_ = os.Remove("/var/data/" + name)
}

func ginMkdir(c *gin.Context) {
	name := c.PostForm("dir")
	// ruleid: vygl.go.gin-echo.path-traversal
	_ = os.Mkdir("/var/uploads/"+name, 0755)
}

func ginStatFile(c *gin.Context) {
	name := c.Query("file")
	// ruleid: vygl.go.gin-echo.path-traversal
	_, _ = os.Stat("/var/data/" + name)
}

func ginTemplateFiles(c *gin.Context) {
	name := c.Query("tmpl")
	// ruleid: vygl.go.gin-echo.path-traversal
	tmpl, _ := template.ParseFiles("/templates/" + name)
	_ = tmpl
}

func ginIoutilWrite(c *gin.Context) {
	name := c.PostForm("dest")
	// ruleid: vygl.go.gin-echo.path-traversal
	_ = ioutil.WriteFile("/var/uploads/"+name, []byte("x"), 0644)
}

func ginHeader(c *gin.Context) {
	name := c.GetHeader("X-File")
	// ruleid: vygl.go.gin-echo.path-traversal
	data, _ := os.ReadFile("/srv/" + name)
	_ = data
}

// --- Echo sources ---

func echoAttachment(c echo.Context) error {
	name := c.QueryParam("doc")
	// ruleid: vygl.go.gin-echo.path-traversal
	return c.Attachment("/srv/docs/"+name, name)
}

func echoParam(c echo.Context) error {
	name := c.Param("name")
	// ruleid: vygl.go.gin-echo.path-traversal
	return c.File("/srv/files/" + name)
}

func echoFormValue(c echo.Context) error {
	name := c.FormValue("dest")
	// ruleid: vygl.go.gin-echo.path-traversal
	_ = os.Mkdir("/var/uploads/"+name, 0755)
	return nil
}

func echoInline(c echo.Context) error {
	name := c.QueryParam("file")
	// ruleid: vygl.go.gin-echo.path-traversal
	return c.Inline("/srv/files/"+name, name)
}

// --- Safe variants ---

var staticAllow = map[string]string{"logo": "/assets/logo.png", "terms": "/assets/terms.pdf"}

func ginServeFileSafe(c *gin.Context) {
	key := c.Query("file")
	path, ok := staticAllow[key]
	if !ok {
		c.Status(http.StatusNotFound)
		return
	}
	// ok: vygl.go.gin-echo.path-traversal
	c.File(path)
}

func ginReadFileSafe(c *gin.Context) {
	name := c.Param("name")
	if strings.Contains(name, "/") || strings.Contains(name, "..") {
		return
	}
	// ok: vygl.go.gin-echo.path-traversal
	data, _ := os.ReadFile("/data/fixed.txt")
	_ = data
}

// Non-request receiver with a same-shaped Query method: not a gin/echo source.
type blobStore struct{}

func (s *blobStore) Query(k string) string { return k }

func readStoredBlob(s *blobStore) {
	name := s.Query("blob")
	// ok: vygl.go.gin-echo.path-traversal
	data, _ := os.ReadFile("/var/blobs/" + name)
	_ = data
}

// Sanitizer: numeric parse breaks the taint before the sink.
func ginReadByID(c *gin.Context) {
	id, _ := strconv.Atoi(c.Query("id"))
	// ok: vygl.go.gin-echo.path-traversal
	data, _ := os.ReadFile("/var/data/" + strconv.Itoa(id) + ".json")
	_ = data
}

// Sanitizer: filepath.Base strips directory components.
func ginServeBasename(c *gin.Context) {
	name := filepath.Base(c.Query("file"))
	// ok: vygl.go.gin-echo.path-traversal
	c.File("/var/www/uploads/" + name)
}

// Wildcard route: the file name is cut out of the raw request path.
func serveSnippet(c *gin.Context) {
	name := strings.TrimPrefix(c.Request.URL.Path, "/snippets/")
	full := filepath.Join("/srv/snippets", name)
	// ruleid: vygl.go.gin-echo.path-traversal
	c.File(full)
}

// Same flow, but names containing ".." are rejected first.
func serveSnippetChecked(c *gin.Context) {
	name := strings.TrimPrefix(c.Request.URL.Path, "/snippets/")
	if strings.Contains(name, "..") {
		c.Status(http.StatusBadRequest)
		return
	}
	full := filepath.Join("/srv/snippets", name)
	// ok: vygl.go.gin-echo.path-traversal
	c.File(full)
}

// Same flow, validated with a containment check on the joined path.
func serveSnippetContained(c *gin.Context) {
	root := "/srv/snippets"
	full := filepath.Join(root, strings.TrimPrefix(c.Request.URL.Path, "/snippets/"))
	if !strings.HasPrefix(full, root+string(filepath.Separator)) {
		c.Status(http.StatusForbidden)
		return
	}
	// ok: vygl.go.gin-echo.path-traversal
	c.File(full)
}

// A check that does not reject leaves the flow open.
func serveSnippetLogged(c *gin.Context) {
	name := c.Param("name")
	if strings.Contains(name, "..") {
		log.Printf("suspicious name %q", name)
	}
	// ruleid: vygl.go.gin-echo.path-traversal
	c.File(filepath.Join("/srv/snippets", name))
}

// An extension check is not a containment check: "../../etc/passwd.txt" passes it.
func serveSnippetSuffixOnly(c *gin.Context) {
	name := c.Param("name")
	if !strings.Contains(name, ".txt") {
		c.Status(http.StatusBadRequest)
		return
	}
	// ruleid: vygl.go.gin-echo.path-traversal
	c.File(filepath.Join("/srv/snippets", name))
}

// A named path validator in the if-with-init form rejects before the file access.
func ensureWithinRoot(root, p string) error { return nil }

func serveSnippetValidated(c *gin.Context) {
	name := c.Param("name")
	if err := ensureWithinRoot("/srv/snippets", name); err != nil {
		c.Status(http.StatusForbidden)
		return
	}
	// ok: vygl.go.gin-echo.path-traversal
	c.File(filepath.Join("/srv/snippets", name))
}

// A negated boolean path validator that rejects is the commonest Go guard idiom.
func isValidFilePath(p string) bool { return false }

// Safe: rejected unless the path validator accepts the value.
func serveSnippetValidatedNegated(c *gin.Context) {
	name := c.Param("name")
	if !isValidFilePath(name) {
		c.Status(http.StatusForbidden)
		return
	}
	// ok: vygl.go.gin-echo.path-traversal
	c.File(filepath.Join("/srv/snippets", name))
}

// A generic validator whose name says nothing about paths is not trusted.
func validate(v any) error { return nil }

// Tainted: struct/field validation does not constrain "../".
func serveSnippetValidatedGeneric(c *gin.Context) {
	name := c.Param("name")
	if err := validate(name); err != nil {
		c.Status(http.StatusForbidden)
		return
	}
	// ruleid: vygl.go.gin-echo.path-traversal
	c.File(filepath.Join("/srv/snippets", name))
}
