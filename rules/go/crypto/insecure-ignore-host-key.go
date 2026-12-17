// License: Apache 2.0 (c) gosec
// Modified for vygl-rules: test annotations and test code changed.
// source: https://github.com/securego/gosec/blob/master/testutils/source.go
// hash: bfb0f42

package main

import (
	"golang.org/x/crypto/ssh"
)

func main() {
	// ruleid: vygl.go.crypto.insecure-ignore-host-key
	_ = ssh.InsecureIgnoreHostKey()
}

func pinned(key ssh.PublicKey) ssh.HostKeyCallback {
	// ok: vygl.go.crypto.insecure-ignore-host-key
	return ssh.FixedHostKey(key)
}
