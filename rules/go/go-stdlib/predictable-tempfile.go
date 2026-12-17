package main

import (
	"io/ioutil"
	"os"
)

func writeUpload(data []byte) error {
	// ruleid: vygl.go.go-stdlib.predictable-tempfile
	return ioutil.WriteFile("/tmp/upload.dat", data, 0600)
}

func createScratch() (*os.File, error) {
	// ruleid: vygl.go.go-stdlib.predictable-tempfile
	return os.Create("/var/tmp/app-scratch.bin")
}

// Safe: os.CreateTemp generates an unpredictable name atomically.
func createScratchSafe() (*os.File, error) {
	// ok: vygl.go.go-stdlib.predictable-tempfile
	return os.CreateTemp("", "app-scratch-*.bin")
}

// Safe: writing to an application-owned directory, not shared /tmp.
func writeUploadSafe(data []byte) error {
	// ok: vygl.go.go-stdlib.predictable-tempfile
	return os.WriteFile("/var/lib/app/upload.dat", data, 0600)
}
