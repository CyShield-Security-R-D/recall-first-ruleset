package main

import (
	"net/http"
	"os"
	"os/exec"
)

func runPing(w http.ResponseWriter, r *http.Request) {
	host := r.URL.Query().Get("host")
	// ruleid: vygl.go.go-stdlib.exec-command-shell-injection
	cmd := exec.Command("sh", "-c", "ping -c1 "+host)
	cmd.Run()
}

func runLookup(w http.ResponseWriter, r *http.Request) {
	domain := r.FormValue("domain")
	// ruleid: vygl.go.go-stdlib.exec-command-shell-injection
	out, _ := exec.Command("/bin/bash", "-c", "dig "+domain).Output()
	w.Write(out)
}

func runZsh(w http.ResponseWriter, r *http.Request) {
	cmd := r.PostFormValue("cmd")
	// ruleid: vygl.go.go-stdlib.exec-command-shell-injection
	out, _ := exec.Command("zsh", "-c", cmd).Output()
	w.Write(out)
}

func runKsh(w http.ResponseWriter, r *http.Request) {
	cmd := r.Header.Get("X-Script")
	// ruleid: vygl.go.go-stdlib.exec-command-shell-injection
	out, _ := exec.Command("ksh", "-c", cmd).Output()
	w.Write(out)
}

func runCtx(w http.ResponseWriter, r *http.Request) {
	host := r.URL.Query().Get("host")
	// ruleid: vygl.go.go-stdlib.exec-command-shell-injection
	out, _ := exec.CommandContext(r.Context(), "bash", "-c", "ping -c1 "+host).Output()
	w.Write(out)
}

func runWindows(w http.ResponseWriter, r *http.Request) {
	input := r.FormValue("input")
	// ruleid: vygl.go.go-stdlib.exec-command-shell-injection
	out, _ := exec.Command("cmd", "/C", "dir "+input).Output()
	w.Write(out)
}

func runPowershell(w http.ResponseWriter, r *http.Request) {
	script := r.URL.Path
	// ruleid: vygl.go.go-stdlib.exec-command-shell-injection
	out, _ := exec.Command("powershell", "-Command", script).Output()
	w.Write(out)
}

func runFromEnv(w http.ResponseWriter, r *http.Request) {
	// ENV is attacker-controlled in some deploy models
	target := os.Getenv("TARGET_HOST")
	// ruleid: vygl.go.go-stdlib.exec-command-shell-injection
	out, _ := exec.Command("sh", "-c", "ping "+target).Output()
	w.Write(out)
}

// Safe: arguments passed as separate exec.Command elements are not
// interpreted by a shell.
func runPingSafe(w http.ResponseWriter, r *http.Request) {
	host := r.URL.Query().Get("host")
	// ok: vygl.go.go-stdlib.exec-command-shell-injection
	cmd := exec.Command("ping", "-c1", host)
	cmd.Run()
}

// Safe: a fully constant shell command with no user input.
func runStatic() {
	// ok: vygl.go.go-stdlib.exec-command-shell-injection
	exec.Command("sh", "-c", "uptime").Run()
}
