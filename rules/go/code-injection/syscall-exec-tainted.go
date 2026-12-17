package launcher

import (
	"net/http"
	"os"
	"os/exec"
	"strconv"
	"syscall"

	"github.com/labstack/echo/v4"
)

// Re-executes into whatever tool the operator named on the command line.
func handOff() error {
	tool := os.Args[1]
	// ruleid: vygl.go.code-injection.syscall-exec-tainted
	return syscall.Exec(tool, []string{tool}, os.Environ())
}

func runReportScript(w http.ResponseWriter, req *http.Request) {
	script := req.URL.Query().Get("script")
	argv := []string{"sh", "-c"}
	argv = append(argv, script)
	// ruleid: vygl.go.code-injection.syscall-exec-tainted
	pid, _ := syscall.ForkExec("/bin/sh", argv, nil)
	w.Write([]byte(strconv.Itoa(pid)))
}

func convertUpload(c echo.Context) error {
	resolved, err := exec.LookPath(c.QueryParam("converter"))
	if err != nil {
		return err
	}
	// ruleid: vygl.go.code-injection.syscall-exec-tainted
	return syscall.Exec(resolved, []string{resolved, "--stdin"}, nil)
}

// Binary and arguments are compile-time constants.
func rotateLogs() error {
	// ok: vygl.go.code-injection.syscall-exec-tainted
	return syscall.Exec("/usr/sbin/logrotate", []string{"logrotate", "/etc/logrotate.conf"}, nil)
}

// Only an integer derived from the request reaches argv.
func tailLines(w http.ResponseWriter, req *http.Request) {
	count, err := strconv.Atoi(req.FormValue("lines"))
	if err != nil {
		http.Error(w, "lines must be numeric", http.StatusBadRequest)
		return
	}
	argv := []string{"tail", "-n", strconv.Itoa(count), "/var/log/app.log"}
	// ok: vygl.go.code-injection.syscall-exec-tainted
	syscall.ForkExec("/usr/bin/tail", argv, nil)
}
