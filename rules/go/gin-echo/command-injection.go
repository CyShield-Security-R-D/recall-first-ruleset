package handlers

import (
	"os"
	"os/exec"
	"strconv"
	"syscall"

	"github.com/gin-gonic/gin"
	"github.com/labstack/echo/v4"
)

// --- Gin sources ---

func ginPing(c *gin.Context) {
	host := c.Query("host")
	// ruleid: vygl.go.gin-echo.command-injection
	out, _ := exec.Command("sh", "-c", "ping -c1 "+host).Output()
	_ = out
}

func ginConvertParam(c *gin.Context) {
	src := c.Param("src")
	// ruleid: vygl.go.gin-echo.command-injection
	cmd := exec.CommandContext(c.Request.Context(), "convert", src, "/tmp/out.png")
	_ = cmd.Run()
}

func ginPostForm(c *gin.Context) {
	name := c.PostForm("name")
	// ruleid: vygl.go.gin-echo.command-injection
	_ = exec.Command("bash", "-c", "zip /tmp/out.zip "+name).Run()
}

func ginHeader(c *gin.Context) {
	ua := c.GetHeader("X-Tool")
	// ruleid: vygl.go.gin-echo.command-injection
	out, _ := exec.Command("sh", "-c", "run "+ua).Output()
	_ = out
}

func ginLookup(c *gin.Context) {
	tool := c.Query("tool")
	// ruleid: vygl.go.gin-echo.command-injection
	path, _ := exec.LookPath(tool)
	_ = path
}

func ginSyscallExec(c *gin.Context) {
	prog := c.Param("prog")
	// ruleid: vygl.go.gin-echo.command-injection
	_ = syscall.Exec(prog, []string{prog}, os.Environ())
}

func ginStartProcess(c *gin.Context) {
	prog := c.DefaultQuery("prog", "ls")
	// ruleid: vygl.go.gin-echo.command-injection
	_, _ = os.StartProcess(prog, []string{prog}, &os.ProcAttr{})
}

// --- Echo sources ---

func echoConvert(c echo.Context) error {
	src := c.QueryParam("src")
	// ruleid: vygl.go.gin-echo.command-injection
	cmd := exec.CommandContext(c.Request().Context(), "convert", src, "/tmp/out.png")
	return cmd.Run()
}

func echoParam(c echo.Context) error {
	name := c.Param("name")
	// ruleid: vygl.go.gin-echo.command-injection
	return exec.Command("bash", "-c", "process "+name).Run()
}

func echoFormValue(c echo.Context) error {
	val := c.FormValue("cmd")
	// ruleid: vygl.go.gin-echo.command-injection
	_, err := exec.Command("sh", "-c", val).Output()
	return err
}

func echoForkExec(c echo.Context) error {
	prog := c.QueryParam("prog")
	// ruleid: vygl.go.gin-echo.command-injection
	_, err := syscall.ForkExec(prog, []string{prog}, nil)
	return err
}

// --- Safe variants ---

var formatAllow = map[string]bool{"png": true, "jpg": true}

func ginConvertSafe(c *gin.Context) {
	format := c.Query("format")
	if !formatAllow[format] {
		c.Status(400)
		return
	}
	// ok: vygl.go.gin-echo.command-injection
	out, _ := exec.Command("convert", "input."+"png", "out.png").Output()
	_ = out
}

func echoSafe(c echo.Context) error {
	// ok: vygl.go.gin-echo.command-injection
	return exec.Command("ping", "-c1", "localhost").Run()
}

// Non-request receiver with a same-shaped Query method: not a gin/echo source.
type jobStore struct{}

func (s *jobStore) Query(k string) string { return k }

func drainJobs(s *jobStore) {
	v := s.Query("job")
	// ok: vygl.go.gin-echo.command-injection
	_ = exec.Command("sh", "-c", "run "+v).Run()
}

// Sanitizer: numeric parse breaks the taint before the sink.
func ginPingCount(c *gin.Context) {
	n, _ := strconv.Atoi(c.Query("count"))
	// ok: vygl.go.gin-echo.command-injection
	_ = exec.Command("ping", "-c", strconv.Itoa(n), "localhost").Run()
}
