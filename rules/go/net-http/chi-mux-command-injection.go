package handlers

import (
	"net/http"
	"os"
	"os/exec"
	"syscall"

	"github.com/go-chi/chi/v5"
	"github.com/gorilla/mux"
)

// --- chi.URLParam sources ---

func chiPing(w http.ResponseWriter, r *http.Request) {
	host := chi.URLParam(r, "host")
	// ruleid: vygl.go.net-http.chi-mux-command-injection
	out, _ := exec.Command("sh", "-c", "ping -c1 "+host).CombinedOutput()
	w.Write(out)
}

func chiRunTool(w http.ResponseWriter, r *http.Request) {
	tool := chi.URLParam(r, "tool")
	// ruleid: vygl.go.net-http.chi-mux-command-injection
	cmd := exec.CommandContext(r.Context(), tool, "--version")
	out, _ := cmd.Output()
	w.Write(out)
}

func chiLookup(w http.ResponseWriter, r *http.Request) {
	prog := chi.URLParam(r, "prog")
	// ruleid: vygl.go.net-http.chi-mux-command-injection
	path, _ := exec.LookPath(prog)
	_ = path
}

func chiSyscall(w http.ResponseWriter, r *http.Request) {
	prog := chi.URLParam(r, "prog")
	// ruleid: vygl.go.net-http.chi-mux-command-injection
	_ = syscall.Exec(prog, []string{prog}, os.Environ())
}

func chiStartProcess(w http.ResponseWriter, r *http.Request) {
	prog := chi.URLParam(r, "prog")
	// ruleid: vygl.go.net-http.chi-mux-command-injection
	_, _ = os.StartProcess(prog, []string{prog}, &os.ProcAttr{})
}

func chiForkExec(w http.ResponseWriter, r *http.Request) {
	prog := chi.URLParam(r, "prog")
	// ruleid: vygl.go.net-http.chi-mux-command-injection
	_, _ = syscall.ForkExec(prog, []string{prog}, nil)
}

// --- mux.Vars sources ---

func muxPing(w http.ResponseWriter, r *http.Request) {
	vars := mux.Vars(r)
	host := vars["host"]
	// ruleid: vygl.go.net-http.chi-mux-command-injection
	out, _ := exec.Command("sh", "-c", "ping -c1 "+host).CombinedOutput()
	w.Write(out)
}

func muxRunTool(w http.ResponseWriter, r *http.Request) {
	vars := mux.Vars(r)
	tool := vars["tool"]
	// ruleid: vygl.go.net-http.chi-mux-command-injection
	cmd := exec.CommandContext(r.Context(), tool, "--help")
	out, _ := cmd.Output()
	w.Write(out)
}

// --- Safe variants ---

// Safe: fully constant invocation with no user input.
func chiStaticSafe(w http.ResponseWriter, r *http.Request) {
	// ok: vygl.go.net-http.chi-mux-command-injection
	out, _ := exec.Command("ping", "-c1", "localhost").CombinedOutput()
	w.Write(out)
}

func muxStaticSafe(w http.ResponseWriter, r *http.Request) {
	// ok: vygl.go.net-http.chi-mux-command-injection
	out, _ := exec.Command("uptime").Output()
	w.Write(out)
}

// --- Allow-listed variants (the mitigation the message recommends) ---

var allowedTools = map[string]bool{"ping": true, "uptime": true}

var allowedBinaries = map[string]string{
	"ping":   "/bin/ping",
	"uptime": "/usr/bin/uptime",
}

// Safe: the path parameter is only executed after an allow-list membership check.
func chiAllowlistedTool(w http.ResponseWriter, r *http.Request) {
	tool := chi.URLParam(r, "tool")
	if allowedTools[tool] {
		// ok: vygl.go.net-http.chi-mux-command-injection
		out, _ := exec.Command(tool, "--version").Output()
		w.Write(out)
	}
}

// Safe: the binary actually run comes out of a fixed allow-list mapping.
func muxAllowlistedBinary(w http.ResponseWriter, r *http.Request) {
	name := mux.Vars(r)["tool"]
	if bin, ok := allowedBinaries[name]; ok {
		// ok: vygl.go.net-http.chi-mux-command-injection
		out, _ := exec.Command(bin, "--version").Output()
		w.Write(out)
	}
}
