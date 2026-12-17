package handlers

import (
	"os"
	"os/exec"
	"strconv"
	"syscall"

	"github.com/gofiber/fiber/v2"
)

func ping(c *fiber.Ctx) error {
	host := c.Query("host")
	// ruleid: vygl.go.fiber.command-injection
	out, err := exec.Command("sh", "-c", "ping -c1 "+host).Output()
	_ = out
	return err
}

func convert(c *fiber.Ctx) error {
	src := c.Params("src")
	// ruleid: vygl.go.fiber.command-injection
	cmd := exec.CommandContext(c.Context(), "convert", src, "/tmp/out.png")
	return cmd.Run()
}

func archive(c *fiber.Ctx) error {
	name := c.FormValue("name")
	// ruleid: vygl.go.fiber.command-injection
	return exec.Command("bash", "-c", "tar czf /tmp/"+name+".tgz /data").Run()
}

func getFile(c *fiber.Ctx) error {
	token := c.Cookies("token")
	// ruleid: vygl.go.fiber.command-injection
	out, _ := exec.Command("getent", token).Output()
	_ = out
	return nil
}

func setHeader(c *fiber.Ctx) error {
	ua := c.Get("User-Agent")
	// ruleid: vygl.go.fiber.command-injection
	cmd := exec.Command("sh", "-c", "logger "+ua)
	return cmd.Run()
}

func lookupBin(c *fiber.Ctx) error {
	tool := c.Query("tool")
	// ruleid: vygl.go.fiber.command-injection
	path, _ := exec.LookPath(tool)
	_ = path
	return nil
}

func spawnSyscall(c *fiber.Ctx) error {
	cmd := c.Query("cmd")
	// ruleid: vygl.go.fiber.command-injection
	return syscall.Exec(cmd, []string{cmd}, os.Environ())
}

func forkExec(c *fiber.Ctx) error {
	prog := c.Params("prog")
	// ruleid: vygl.go.fiber.command-injection
	_, err := syscall.ForkExec(prog, []string{prog}, nil)
	return err
}

func startProc(c *fiber.Ctx) error {
	prog := c.Params("prog")
	// ruleid: vygl.go.fiber.command-injection
	_, err := os.StartProcess(prog, []string{prog}, &os.ProcAttr{})
	return err
}

var formatAllow = map[string]bool{"png": true, "jpg": true}

func convertSafe(c *fiber.Ctx) error {
	format := c.Query("format")
	if !formatAllow[format] {
		return c.SendStatus(400)
	}
	// ok: vygl.go.fiber.command-injection
	return exec.Command("convert", "input.png", "out.png").Run()
}

func registerCmdRoutes(app *fiber.App) {
	app.Get("/run", func(c *fiber.Ctx) error {
		bin := c.Query("bin")
		// ruleid: vygl.go.fiber.command-injection
		return exec.Command(bin).Run()
	})
}

type cmdAPI struct{}

func (a *cmdAPI) runTool(c *fiber.Ctx) error {
	bin := c.Params("bin")
	// ruleid: vygl.go.fiber.command-injection
	return exec.Command(bin).Run()
}

func pingCount(c *fiber.Ctx) error {
	n, _ := strconv.Atoi(c.Query("count"))
	// ok: vygl.go.fiber.command-injection
	return exec.Command("ping", "-c", strconv.Itoa(n), "localhost").Run()
}

// Same-shaped method call on a non-request value: must NOT be a taint source.
type jobStore struct{}

func (s *jobStore) Query(k string) string { return k }

func drainJobs(s *jobStore) {
	v := s.Query("job")
	// ok: vygl.go.fiber.command-injection
	exec.Command("sh", "-c", "run "+v).Run()
}
