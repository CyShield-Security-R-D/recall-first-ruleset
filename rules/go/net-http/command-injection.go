package handlers

import (
	"net/http"
	"os"
	"os/exec"
	"syscall"
)

func ping(w http.ResponseWriter, r *http.Request) {
	host := r.URL.Query().Get("host")
	// ruleid: vygl.go.net-http.command-injection
	out, _ := exec.Command("sh", "-c", "ping -c1 "+host).CombinedOutput()
	w.Write(out)
}

func runTool(w http.ResponseWriter, r *http.Request) {
	tool := r.FormValue("tool")
	// ruleid: vygl.go.net-http.command-injection
	cmd := exec.CommandContext(r.Context(), tool, "--version")
	out, _ := cmd.Output()
	w.Write(out)
}

func runScript(w http.ResponseWriter, r *http.Request) {
	script := r.PostFormValue("script")
	// ruleid: vygl.go.net-http.command-injection
	out, _ := exec.Command("bash", "-c", script).Output()
	w.Write(out)
}

func runFromHeader(w http.ResponseWriter, r *http.Request) {
	cmd := r.Header.Get("X-Run-Cmd")
	// ruleid: vygl.go.net-http.command-injection
	out, _ := exec.Command("sh", "-c", cmd).CombinedOutput()
	w.Write(out)
}

func runFromCookie(w http.ResponseWriter, r *http.Request) {
	c, _ := r.Cookie("job")
	// ruleid: vygl.go.net-http.command-injection
	out, _ := exec.Command("sh", "-c", "run "+c.Value).Output()
	w.Write(out)
}

func runFromPath(w http.ResponseWriter, r *http.Request) {
	// ruleid: vygl.go.net-http.command-injection
	out, _ := exec.Command("sh", "-c", "ls "+r.URL.Path).Output()
	w.Write(out)
}

func lookupPath(w http.ResponseWriter, r *http.Request) {
	tool := r.URL.Query().Get("tool")
	// ruleid: vygl.go.net-http.command-injection
	path, _ := exec.LookPath(tool)
	_ = path
}

func spawnSyscall(w http.ResponseWriter, r *http.Request) {
	prog := r.FormValue("prog")
	// ruleid: vygl.go.net-http.command-injection
	_ = syscall.Exec(prog, []string{prog}, os.Environ())
}

func forkExec(w http.ResponseWriter, r *http.Request) {
	prog := r.PostFormValue("prog")
	// ruleid: vygl.go.net-http.command-injection
	_, _ = syscall.ForkExec(prog, []string{prog}, nil)
}

func startProc(w http.ResponseWriter, r *http.Request) {
	prog := r.URL.Query().Get("prog")
	// ruleid: vygl.go.net-http.command-injection
	_, _ = os.StartProcess(prog, []string{prog}, &os.ProcAttr{})
}

// Safe: no user input reaches exec — fully constant invocation.
func pingSafe(w http.ResponseWriter, r *http.Request) {
	// ok: vygl.go.net-http.command-injection
	out, _ := exec.Command("ping", "-c1", "localhost").CombinedOutput()
	w.Write(out)
}
