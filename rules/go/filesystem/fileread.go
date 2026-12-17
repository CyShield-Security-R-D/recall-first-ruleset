// License: Apache 2.0 (c) gosec
// Modified for vygl-rules: test annotations and test code changed.
// source: https://github.com/securego/gosec/blob/master/testutils/source.go
// hash: bfb0f42

package main

import (
	"bufio"
	"fmt"
	"io/ioutil"
	"log"
	"net/http"
	"os"
	"path/filepath"
	"strconv"
	"strings"
)

func mainenvreadfile() {
	f := os.Getenv("tainted_file")
	// ruleid:vygl.go.filesystem.fileread
	body, err := ioutil.ReadFile(f)
	if err != nil {
		log.Printf("Error: %v\n", err)
	}
	log.Print(body)
}

func mainqueryopen() {
	http.HandleFunc("/bar", func(w http.ResponseWriter, r *http.Request) {
		title := r.URL.Query().Get("title")
		// ruleid:vygl.go.filesystem.fileread
		f, err := os.Open(title)
		if err != nil {
			fmt.Printf("Error: %v\n", err)
		}
		body := make([]byte, 5)
		if _, err = f.Read(body); err != nil {
			fmt.Printf("Error: %v\n", err)
		}
		fmt.Fprintf(w, "%s", body)
	})
	log.Fatal(http.ListenAndServe(":3000", nil))
}

func mainqueryopenfile() {
	http.HandleFunc("/bar", func(w http.ResponseWriter, r *http.Request) {
		title := r.URL.Query().Get("title")
		// ruleid:vygl.go.filesystem.fileread
		f, err := os.OpenFile(title, os.O_RDWR|os.O_CREATE, 0755)
		if err != nil {
			fmt.Printf("Error: %v\n", err)
		}
		body := make([]byte, 5)
		if _, err = f.Read(body); err != nil {
			fmt.Printf("Error: %v\n", err)
		}
		fmt.Fprintf(w, "%s", body)
	})
	log.Fatal(http.ListenAndServe(":3000", nil))
}

func mainenvreadfileappend() {
	f2 := os.Getenv("tainted_file2")
	// ruleid:vygl.go.filesystem.fileread
	body, err := ioutil.ReadFile("/tmp/" + f2)
	if err != nil {
		log.Printf("Error: %v\n", err)
	}
	log.Print(body)
}

func mainstdinopenjoin() {
	reader := bufio.NewReader(os.Stdin)
	fmt.Print("Please enter file to read: ")
	file, _ := reader.ReadString('\n')
	file = file[:len(file)-1]
	// ruleid:vygl.go.filesystem.fileread
	f, err := os.Open(filepath.Join("/tmp/service/", file))
	if err != nil {
		fmt.Printf("Error: %v\n", err)
	}
	contents := make([]byte, 15)
	if _, err = f.Read(contents); err != nil {
		fmt.Printf("Error: %v\n", err)
	}
	fmt.Println(string(contents))
}

func mainenvreadfilejointwice() {
	dir := os.Getenv("server_root")
	f3 := os.Getenv("tainted_file3")
	// edge case where both a binary expression and file Join are used.
	// ruleid:vygl.go.filesystem.fileread
	body, err := ioutil.ReadFile(filepath.Join("/var/"+dir, f3))
	if err != nil {
		log.Printf("Error: %v\n", err)
	}
	log.Print(body)
}

func mainenvwritefile() {
	dest := os.Getenv("upload_path")
	// ruleid:vygl.go.filesystem.fileread
	err := os.WriteFile("/srv/"+dest, []byte("data"), 0644)
	if err != nil {
		log.Printf("Error: %v\n", err)
	}
}

func mainenvcreatefile() {
	dest := os.Getenv("dest_path")
	// ruleid:vygl.go.filesystem.fileread
	f, err := os.Create("/var/uploads/" + dest)
	if err != nil {
		log.Printf("Error: %v\n", err)
	}
	if f != nil {
		f.Close()
	}
}

func mainenvmkdir() {
	dir := os.Getenv("dir_name")
	// ruleid:vygl.go.filesystem.fileread
	err := os.Mkdir("/var/data/"+dir, 0755)
	if err != nil {
		log.Printf("Error: %v\n", err)
	}
}

func mainenvremove() {
	target := os.Getenv("target_file")
	// ruleid:vygl.go.filesystem.fileread
	err := os.Remove("/var/data/" + target)
	if err != nil {
		log.Printf("Error: %v\n", err)
	}
}

func maincleanshouldTN() {
	repoFile := "path_of_file"
	cleanRepoFile := filepath.Clean(repoFile)
	// ok:vygl.go.filesystem.fileread
	_, err := os.OpenFile(cleanRepoFile, os.O_RDONLY, 0600)
	if err != nil {
		panic(err)
	}
}

func openFile(filePath string) {
	// ok:vygl.go.filesystem.fileread
	_, err := os.OpenFile(filepath.Clean(filePath), os.O_RDONLY, 0600)
	if err != nil {
		panic(err)
	}
}

func mainintraproceduralopen() {
	repoFile := "path_of_file"
	openFile(repoFile)
}

func mainfilepathrelTN() {
	repoFile := "path_of_file"
	relFile, err := filepath.Rel("./", repoFile)
	if err != nil {
		panic(err)
	}
	// ok:vygl.go.filesystem.fileread
	_, err = os.OpenFile(relFile, os.O_RDONLY, 0600)
	if err != nil {
		panic(err)
	}
}

// Same-shaped Query method on a non-framework store type: not request data.
type docStore struct{}

func (s *docStore) Query(k string) string { return k }

func openStoredDoc(s *docStore) {
	name := s.Query("doc")
	// ok:vygl.go.filesystem.fileread
	f, err := os.Open(name)
	if err != nil {
		log.Printf("Error: %v\n", err)
	}
	_ = f
}

// filepath.Base strips directory components: only a basename survives.
func mainenvbasename() {
	name := filepath.Base(os.Getenv("tainted_file"))
	// ok:vygl.go.filesystem.fileread
	body, err := ioutil.ReadFile(name)
	if err != nil {
		log.Printf("Error: %v\n", err)
	}
	log.Print(body)
}

// Numeric parse breaks the taint from the environment value.
func mainenvshard() {
	n, _ := strconv.Atoi(os.Getenv("shard"))
	p := strconv.Itoa(n)
	// ok:vygl.go.filesystem.fileread
	body, err := ioutil.ReadFile(p)
	if err != nil {
		log.Printf("Error: %v\n", err)
	}
	log.Print(body)
}


// A variable element joined under a base is the traversal shape.
func readTenantFile(baseDir, name string) {
	p := filepath.Join(baseDir, name)
	// ruleid:vygl.go.filesystem.fileread
	body, err := os.ReadFile(p)
	if err != nil {
		log.Printf("Error: %v\n", err)
	}
	log.Print(body)
}

// Containment check that rejects: the joined path is validated before use.
func readTenantFileChecked(baseDir, name string) error {
	p := filepath.Join(baseDir, name)
	if !strings.HasPrefix(p, filepath.Clean(baseDir)+string(os.PathSeparator)) {
		return fmt.Errorf("path escapes base: %s", name)
	}
	// ok:vygl.go.filesystem.fileread
	body, err := os.ReadFile(p)
	if err != nil {
		return err
	}
	log.Print(body)
	return nil
}

// A check that only logs does not stop the flow.
func readTenantFileLoggedOnly(baseDir, name string) {
	p := filepath.Join(baseDir, name)
	if !strings.HasPrefix(p, baseDir) {
		log.Printf("suspicious path %s", p)
	}
	// ruleid:vygl.go.filesystem.fileread
	body, _ := os.ReadFile(p)
	log.Print(body)
}


// filepath.Rel based containment check.
func removeUnderRoot(root, name string) error {
	p := filepath.Join(root, name)
	rel, err := filepath.Rel(root, p)
	if err != nil || strings.HasPrefix(rel, "..") {
		return fmt.Errorf("outside root")
	}
	// ok:vygl.go.filesystem.fileread
	return os.Remove(p)
}




// The environment value is the file CONTENT, the path is constant.
func writeEnvDump() error {
	// ok:vygl.go.filesystem.fileread
	return os.WriteFile("/var/run/app/env.dump", []byte(os.Getenv("APP_MODE")), 0600)
}

// Integer formatting cannot carry a traversal sequence.
func openShard(n int) {
	// ok:vygl.go.filesystem.fileread
	f, _ := os.Open(fmt.Sprintf("/var/data/shard-%04d.db", n))
	_ = f
}

// String formatting of a variable into a path can.
func openReport(name string) {
	// ruleid:vygl.go.filesystem.fileread
	f, _ := os.Open(fmt.Sprintf("/var/reports/%s.pdf", name))
	_ = f
}

// Explicit argument index and width flags are still string verbs.
func openIndexed(name string) {
	// ruleid:vygl.go.filesystem.fileread
	f, _ := os.Open(fmt.Sprintf("/var/reports/%[1]s.pdf", name))
	_ = f
}

// The layout is a variable, so nothing is known about its verbs.
var reportLayout = "/var/reports/%s/%s.pdf"

func openByLayout(tenant, name string) {
	// ruleid:vygl.go.filesystem.fileread
	f, _ := os.Open(fmt.Sprintf(reportLayout, tenant, name))
	_ = f
}

// Joining a base directory with constant names cannot add a traversal sequence.
func openAppLog(logDir string) {
	// ok:vygl.go.filesystem.fileread
	f, _ := os.OpenFile(filepath.Join(logDir, "application.log"), os.O_APPEND|os.O_CREATE|os.O_WRONLY, 0600)
	_ = f
	// ok:vygl.go.filesystem.fileread
	body, _ := os.ReadFile(filepath.Join(logDir, "langs", "en.json"))
	log.Print(body)
}

// One variable element after the base is enough to make the join a traversal shape again.
func openTenantLog(logDir, tenant string) {
	// ruleid:vygl.go.filesystem.fileread
	f, _ := os.OpenFile(filepath.Join(logDir, tenant, "application.log"), os.O_APPEND|os.O_CREATE|os.O_WRONLY, 0600)
	_ = f
}
