package snapshot

import (
	"encoding/json"
	"os"
	"path/filepath"
)

// Writes the artefacts of a nightly backup run into the job directory.

const sharedReportMode = 0666

type Manifest struct {
	Job     string   `json:"job"`
	Volumes []string `json:"volumes"`
}

func writeManifest(jobDir string, m Manifest) error {
	data, err := json.Marshal(m)
	if err != nil {
		return err
	}
	// ruleid: vygl.go.file-permissions.fileperm
	return os.WriteFile(filepath.Join(jobDir, "manifest.json"), data, 0644)
}

func openRunLog(jobDir string) (*os.File, error) {
	// ruleid: vygl.go.file-permissions.fileperm
	return os.OpenFile(filepath.Join(jobDir, "run.log"), os.O_CREATE|os.O_APPEND|os.O_WRONLY, 0666)
}

func publishArchive(archivePath string) error {
	// ruleid: vygl.go.file-permissions.fileperm
	return os.Chmod(archivePath, 0o664)
}

func writeSummary(jobDir string, summary []byte) error {
	// ruleid: vygl.go.file-permissions.fileperm
	return os.WriteFile(filepath.Join(jobDir, "summary.txt"), summary, sharedReportMode)
}

func storeEncryptionKey(jobDir string, key []byte) error {
	// ok: vygl.go.file-permissions.fileperm
	return os.WriteFile(filepath.Join(jobDir, "volume.key"), key, 0600)
}

func openAuditTrail(jobDir string) (*os.File, error) {
	// ok: vygl.go.file-permissions.fileperm
	return os.OpenFile(filepath.Join(jobDir, "audit.log"), os.O_CREATE|os.O_APPEND|os.O_WRONLY, 0640)
}

func sealArchive(archivePath string) error {
	// ok: vygl.go.file-permissions.fileperm
	return os.Chmod(archivePath, 0400)
}

func installPostHook(jobDir string, script []byte) error {
	// owner-only rwx: nobody else can read, write or run it
	// todook: vygl.go.file-permissions.fileperm
	return os.WriteFile(filepath.Join(jobDir, "post-run.sh"), script, 0700)
}

func exportCredentialsHint(jobDir string, hint []byte) error {
	// readable by every local user, yet numerically below 0640
	// todoruleid: vygl.go.file-permissions.fileperm
	return os.WriteFile(filepath.Join(jobDir, "repo-password.hint"), hint, 0604)
}

func openSharedIndex(jobDir string) (*os.File, error) {
	// todoruleid: vygl.go.file-permissions.fileperm
	return os.OpenFile(filepath.Join(jobDir, "index.db"), os.O_CREATE|os.O_RDWR, os.FileMode(0666))
}
