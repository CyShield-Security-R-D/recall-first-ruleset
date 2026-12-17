// License: Apache 2.0 (c) gosec
// Modified for vygl-rules: test annotations changed.
// source: https://github.com/securego/gosec/blob/master/testutils/source.go
// hash: bfb0f42

package main

import (
	"math/rand"
	mrand "math/rand"
)

func bad1() {
	bad := rand.Int()
	println(bad)
}

func bad2() {
	// ok: vygl.go.crypto.weakrandsource
	good, _ := rand.Read(nil)
	println(good)
	// ruleid: vygl.go.crypto.weakrandsource
	bad := mrand.Int31()
	println(bad)
}

func badnewsource() {
	gen := rand.New(rand.NewSource(10))
	bad := gen.Int()
	println(bad)
}

func badIntn() {
	bad := rand.Intn(10)
	println(bad)
}
