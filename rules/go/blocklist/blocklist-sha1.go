// License: Apache 2.0
// Modified for vygl-rules: test annotations changed.
package main

// ruleid: vygl.go.blocklist.blocklist-sha1
import (
	"crypto/sha1"
	"fmt"
)

func mainSHA1() {
	h := sha1.New()
	h.Write([]byte("stuff"))
}

func mainSHA1Sum() {
	out := sha1.Sum([]byte("stuff"))
	fmt.Println(out)
}
