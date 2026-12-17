package bridge

import (
	"reflect"
)

type hostCallback func(args []reflect.Value) []reflect.Value

// The signature is whatever the plugin registry hands us.
func exportToScript(signature reflect.Type, body hostCallback) interface{} {
	// ruleid: vygl.go.reflection.reflect-makefunc-dynamic
	synthesized := reflect.MakeFunc(signature, body)
	return synthesized.Interface()
}

// Fills a nil func field with a stub of the same shape.
func stubField(slot reflect.Value) {
	// ruleid: vygl.go.reflection.reflect-makefunc-dynamic
	stub := reflect.MakeFunc(slot.Type(), func(in []reflect.Value) []reflect.Value {
		return []reflect.Value{reflect.Zero(slot.Type().Out(0))}
	})
	slot.Set(stub)
}

// Shape is pinned by a literal function type.
func doubler() func(int) int {
	impl := func(in []reflect.Value) []reflect.Value {
		return []reflect.Value{reflect.ValueOf(int(in[0].Int()) * 2)}
	}
	// ok: vygl.go.reflection.reflect-makefunc-dynamic
	made := reflect.MakeFunc(reflect.TypeOf(func(int) int { return 0 }), impl)
	return made.Interface().(func(int) int)
}

func plainDoubler() func(int) int {
	// ok: vygl.go.reflection.reflect-makefunc-dynamic
	return func(n int) int { return n * 2 }
}
