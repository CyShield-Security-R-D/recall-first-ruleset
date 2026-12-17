package handlers

import (
	"net/http"
	"strconv"

	gocmd "github.com/go-cmd/cmd"
	"github.com/bitfield/script"
)

// --- go-cmd/cmd sinks ---

func goCmdRunTool(w http.ResponseWriter, r *http.Request) {
	tool := r.URL.Query().Get("tool")
	// ruleid: vygl.go.injection.go-cmd-script-injection
	c := gocmd.NewCmd(tool, "--version")
	<-c.Start()
}

func goCmdPing(w http.ResponseWriter, r *http.Request) {
	host := r.FormValue("host")
	// ruleid: vygl.go.injection.go-cmd-script-injection
	c := gocmd.NewCmd("ping", "-c1", host)
	statusChan := c.Start()
	<-statusChan
}

func goCmdPostForm(w http.ResponseWriter, r *http.Request) {
	prog := r.PostFormValue("prog")
	// ruleid: vygl.go.injection.go-cmd-script-injection
	c := gocmd.NewCmd(prog)
	<-c.Start()
}

// --- bitfield/script sinks ---

func scriptExecQuery(w http.ResponseWriter, r *http.Request) {
	cmd := r.URL.Query().Get("cmd")
	// ruleid: vygl.go.injection.go-cmd-script-injection
	out, _ := script.Exec(cmd).String()
	w.Write([]byte(out))
}

func scriptExecHeader(w http.ResponseWriter, r *http.Request) {
	line := r.Header.Get("X-Script")
	// ruleid: vygl.go.injection.go-cmd-script-injection
	out, _ := script.Exec("sh -c " + line).String()
	w.Write([]byte(out))
}

func scriptExecPath(w http.ResponseWriter, r *http.Request) {
	// ruleid: vygl.go.injection.go-cmd-script-injection
	out, _ := script.Exec("ls " + r.URL.Path).String()
	w.Write([]byte(out))
}

// --- Safe variant ---

func goCmdSafe(w http.ResponseWriter, r *http.Request) {
	// ok: vygl.go.injection.go-cmd-script-injection
	c := gocmd.NewCmd("uptime")
	<-c.Start()
}

func scriptExecSafe(w http.ResponseWriter, r *http.Request) {
	// ok: vygl.go.injection.go-cmd-script-injection
	out, _ := script.Exec("uptime").String()
	w.Write([]byte(out))
}

// Same-shaped Query method on a non-framework prefs type: not request data.
type toolPrefs struct{}

func (p *toolPrefs) Query(k string) string { return k }

func runPreferredTool(p *toolPrefs) {
	tool := p.Query("tool")
	// ok: vygl.go.injection.go-cmd-script-injection
	c := gocmd.NewCmd(tool, "--version")
	<-c.Start()
}

// Numeric parse breaks the taint before the command argument.
func goCmdCount(w http.ResponseWriter, r *http.Request) {
	n, _ := strconv.Atoi(r.URL.Query().Get("count"))
	// ok: vygl.go.injection.go-cmd-script-injection
	c := gocmd.NewCmd("ping", "-c", strconv.Itoa(n), "localhost")
	<-c.Start()
}
