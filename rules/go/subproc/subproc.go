// License: Apache 2.0 (c) gosec
// Modified for vygl-rules: test annotations and test code changed.
// source: https://github.com/securego/gosec/blob/master/testutils/source.go
// hash: bfb0f42

package main

import (
	"context"
	"fmt"
	"log"
	"os"
	"os/exec"
	"syscall"
)

func foo1() {
	// ok: vygl.go.subproc.subproc
	err := exec.CommandContext(context.Background(), "git", "rev-parse", "--show-toplavel").Run()
	if err != nil {
		log.Fatal(err)
	}
	log.Printf("Command finished with error: %v", err)
}

func foo2() {
	// ruleid: vygl.go.subproc.subproc
	err := exec.CommandContext(context.Background(), os.Args[0], "5").Run()
	if err != nil {
		log.Fatal(err)
	}
	log.Printf("Command finished with error: %v", err)
}

func foo3() {
	run := "sleep" + os.Getenv("SOMETHING")
	// ruleid: vygl.go.subproc.subproc
	cmd := exec.Command(run, "5")
	err := cmd.Start()
	if err != nil {
		log.Fatal(err)
	}
	log.Printf("Waiting for command to finish...")
	err = cmd.Wait()
	log.Printf("Command finished with error: %v", err)
}

func foo4(command string) {
	// ruleid: vygl.go.subproc.subproc
	cmd := exec.Command(command, "5")
	err := cmd.Start()
	if err != nil {
		log.Fatal(err)
	}
	log.Printf("Waiting for command to finish...")
	err = cmd.Wait()
}

func foo5() {
	foo4("sleep")
}

func foo6(a string, c string) {
	// ruleid: vygl.go.subproc.subproc
	cmd := exec.Command(c)
	err := cmd.Start()
	if err != nil {
		log.Fatal(err)
	}
	log.Printf("Waiting for command to finish...")
	err = cmd.Wait()
	// ruleid: vygl.go.subproc.subproc
	cmd = exec.Command(a)
	err = cmd.Start()
	if err != nil {
		log.Fatal(err)
	}
	log.Printf("Waiting for command to finish...")
	err = cmd.Wait()
}

func foo7() {
	foo6("ll", "ls")
}

func foo8() {
	err := syscall.Exec("/bin/cat", []string{"/etc/passwd"}, nil)
	if err != nil {
		fmt.Printf("Error: %v\n", err)
	}
}

func foo9(command string) {
	// ruleid: vygl.go.subproc.subproc
	_, err := syscall.ForkExec(command, []string{}, nil)
	if err != nil {
		fmt.Printf("Error: %v\n", err)
	}
}

func foo10() {
	foo9("sleep")
}

func foo11(command string) {
	// ruleid: vygl.go.subproc.subproc
	_, _, err := syscall.StartProcess(command, []string{}, nil)
	if err != nil {
		fmt.Printf("Error: %v\n", err)
	}
}

func foo12() {
	foo11("sleep")
}

func foo13() {
	run := "sleep"
	cmd := exec.Command(run, "5")
	err := cmd.Start()
	if err != nil {
		log.Fatal(err)
	}
	log.Printf("Waiting for command to finish...")
	err = cmd.Wait()
	log.Printf("Command finished with error: %v", err)
}

func foo14() {
	// ruleid: vygl.go.subproc.subproc
	err := exec.CommandContext(context.Background(), os.Args[0], "5").Run()
	if err != nil {
		log.Fatal(err)
	}
	log.Printf("Command finished with error: %v", err)
}

func foo15(prog string) {
	// ruleid: vygl.go.subproc.subproc
	_, _, err := os.StartProcess(prog, []string{prog}, &os.ProcAttr{})
	if err != nil {
		fmt.Printf("Error: %v\n", err)
	}
}

func foo16() {
	foo15("sleep")
}

// The binary is resolved from a constant name with exec.LookPath: nothing variable picks it.
func runResolvedTool() error {
	toolPath, err := exec.LookPath("mergecap")
	if err != nil {
		return err
	}
	// ok: vygl.go.subproc.subproc
	return exec.Command(toolPath, "-h").Run()
}

// Resolving a variable name does not help.
func runNamedTool(name string) error {
	toolPath, err := exec.LookPath(name)
	if err != nil {
		return err
	}
	// ruleid: vygl.go.subproc.subproc
	return exec.Command(toolPath, "-h").Run()
}
