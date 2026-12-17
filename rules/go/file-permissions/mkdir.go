package agent

import (
	"os"
	"path/filepath"
)

// Directory layout prepared by the device agent on first boot.

type Layout struct {
	Root string
}

func (l Layout) prepareSpool() error {
	// ruleid: vygl.go.file-permissions.mkdir
	return os.MkdirAll(filepath.Join(l.Root, "spool", "outbound"), 0755)
}

func (l Layout) prepareScratch() error {
	// ruleid: vygl.go.file-permissions.mkdir
	return os.Mkdir(filepath.Join(l.Root, "scratch"), 0777)
}

func (l Layout) prepareUploads() error {
	// ruleid: vygl.go.file-permissions.mkdir
	return os.MkdirAll(filepath.Join(l.Root, "uploads"), 0770)
}

func (l Layout) prepareSecrets() error {
	// ok: vygl.go.file-permissions.mkdir
	return os.MkdirAll(filepath.Join(l.Root, "secrets"), 0700)
}

func (l Layout) prepareFirmwareCache() error {
	// ok: vygl.go.file-permissions.mkdir
	return os.Mkdir(filepath.Join(l.Root, "firmware"), 0750)
}

func (l Layout) prepareState() error {
	// ok: vygl.go.file-permissions.mkdir
	return os.MkdirAll(filepath.Join(l.Root, "state"), 0o700)
}

func (l Layout) prepareMetrics() error {
	// os.ModePerm is 0777
	// todoruleid: vygl.go.file-permissions.mkdir
	return os.MkdirAll(filepath.Join(l.Root, "metrics"), os.ModePerm)
}

func (l Layout) prepareLogs() error {
	// ruleid: vygl.go.file-permissions.mkdir
	return os.MkdirAll(filepath.Join(l.Root, "logs"), 0o755)
}

func (l Layout) prepareInbox() error {
	// todoruleid: vygl.go.file-permissions.mkdir
	return os.Mkdir(filepath.Join(l.Root, "inbox"), os.FileMode(0777))
}

func (l Layout) prepareCrashDumps() error {
	// world read+traverse, numerically below 0750
	// todoruleid: vygl.go.file-permissions.mkdir
	return os.Mkdir(filepath.Join(l.Root, "crash"), 0705)
}
