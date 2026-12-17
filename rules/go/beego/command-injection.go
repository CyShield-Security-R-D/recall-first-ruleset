package controllers

import (
	"os"
	"os/exec"
	"strconv"
	"syscall"

	beego "github.com/beego/beego/v2/server/web"
)

type PingController struct {
	beego.Controller
}

func (c *PingController) PingShell() {
	host := c.GetString("host")
	// ruleid: vygl.go.beego.command-injection
	out, _ := exec.Command("sh", "-c", "ping -c1 "+host).Output()
	c.Ctx.WriteString(string(out))
}

func (c *PingController) RunTool() {
	tool := c.GetString("tool")
	// ruleid: vygl.go.beego.command-injection
	cmd := exec.CommandContext(c.Ctx.Request.Context(), tool, "--version")
	out, _ := cmd.Output()
	c.Ctx.WriteString(string(out))
}

func (c *PingController) RunScript() {
	script := c.Input().Query("script")
	// ruleid: vygl.go.beego.command-injection
	out, _ := exec.Command("bash", "-c", script).Output()
	c.Ctx.WriteString(string(out))
}

func (c *PingController) RunParam() {
	prog := c.Ctx.Input.Param(":prog")
	// ruleid: vygl.go.beego.command-injection
	out, _ := exec.Command("sh", "-c", "run "+prog).Output()
	c.Ctx.WriteString(string(out))
}

func (c *PingController) LookupBin() {
	tool := c.GetString("tool")
	// ruleid: vygl.go.beego.command-injection
	path, _ := exec.LookPath(tool)
	c.Ctx.WriteString(path)
}

func (c *PingController) SpawnSyscall() {
	prog := c.GetString("prog")
	// ruleid: vygl.go.beego.command-injection
	_ = syscall.Exec(prog, []string{prog}, os.Environ())
}

func (c *PingController) StartProc() {
	prog := c.Input().Query("prog")
	// ruleid: vygl.go.beego.command-injection
	_, _ = os.StartProcess(prog, []string{prog}, &os.ProcAttr{})
}

func (c *PingController) ForkExec() {
	prog := c.GetString("prog")
	// ruleid: vygl.go.beego.command-injection
	_, _ = syscall.ForkExec(prog, []string{prog}, nil)
}

// Safe: fully constant invocation, no user data reaches exec.
func (c *PingController) PingSafe() {
	// ok: vygl.go.beego.command-injection
	out, _ := exec.Command("ping", "-c1", "localhost").CombinedOutput()
	c.Ctx.WriteString(string(out))
}

// Safe: request value is sanitized to an integer before reaching exec.
func (c *PingController) PingCount() {
	rawCount := c.GetString("count")
	count, err := strconv.Atoi(rawCount)
	if err != nil {
		return
	}
	// ok: vygl.go.beego.command-injection
	out, _ := exec.Command("ping", "-c", strconv.Itoa(count), "localhost").Output()
	c.Ctx.WriteString(string(out))
}

// Safe: GetString on a viper-like config struct, not a Beego controller —
// this value is operator-controlled, not request data.
type toolConfig struct {
	pingBin string
}

func (t *toolConfig) GetString(key string) string { return t.pingBin }

func warmupPing(cfg *toolConfig) {
	bin := cfg.GetString("ping_bin")
	// ok: vygl.go.beego.command-injection
	_ = exec.Command(bin, "-c1", "localhost").Run()
}
