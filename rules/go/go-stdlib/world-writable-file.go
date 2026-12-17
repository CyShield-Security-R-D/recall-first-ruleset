package main

import "os"

func writeConfig(data []byte) error {
	// ruleid: vygl.go.go-stdlib.world-writable-file
	return os.WriteFile("/etc/app/config.yaml", data, 0666)
}

func openLog() (*os.File, error) {
	// ruleid: vygl.go.go-stdlib.world-writable-file
	return os.OpenFile("/var/log/app.log", os.O_CREATE|os.O_WRONLY, 0o777)
}

func makeSpoolDir() error {
	// ruleid: vygl.go.go-stdlib.world-writable-file
	return os.MkdirAll("/var/spool/app", 0775)
}

// Safe: owner-only read/write.
func writeSecret(data []byte) error {
	// ok: vygl.go.go-stdlib.world-writable-file
	return os.WriteFile("/etc/app/secret.key", data, 0600)
}

// Safe: owner rwx, group rx, no world write.
func makePrivateDir() error {
	// ok: vygl.go.go-stdlib.world-writable-file
	return os.MkdirAll("/etc/app", 0750)
}
