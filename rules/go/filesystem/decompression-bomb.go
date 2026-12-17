package ingest

import (
	"archive/tar"
	"archive/zip"
	"bytes"
	"compress/gzip"
	"compress/zlib"
	"io"
	"net/http"
	"os"
)

// Log ingestion endpoint: agents upload compressed log bundles.

const maxExpandedBytes = 256 << 20

func storeGzipUpload(w http.ResponseWriter, r *http.Request) {
	zr, err := gzip.NewReader(r.Body)
	if err != nil {
		http.Error(w, "bad gzip stream", http.StatusBadRequest)
		return
	}
	defer zr.Close()

	out, err := os.CreateTemp("", "bundle-*.log")
	if err != nil {
		http.Error(w, "storage unavailable", http.StatusInternalServerError)
		return
	}
	defer out.Close()
	// ruleid: vygl.go.filesystem.decompression-bomb
	if _, err := io.Copy(out, zr); err != nil {
		http.Error(w, "copy failed", http.StatusInternalServerError)
	}
}

func inflateFrame(frame []byte, dst io.Writer) error {
	zr, err := zlib.NewReader(bytes.NewReader(frame))
	if err != nil {
		return err
	}
	defer zr.Close()
	scratch := make([]byte, 32*1024)
	// ruleid: vygl.go.filesystem.decompression-bomb
	_, err = io.CopyBuffer(dst, zr, scratch)
	return err
}

func unpackTarball(src io.Reader, sink func(name string) (io.WriteCloser, error)) error {
	gz, err := gzip.NewReader(src)
	if err != nil {
		return err
	}
	tr := tar.NewReader(gz)
	for {
		hdr, err := tr.Next()
		if err == io.EOF {
			return nil
		}
		if err != nil {
			return err
		}
		dst, err := sink(hdr.Name)
		if err != nil {
			return err
		}
		// ruleid: vygl.go.filesystem.decompression-bomb
		_, err = io.Copy(dst, tr)
		dst.Close()
		if err != nil {
			return err
		}
	}
}

func concatZipEntries(bundlePath string, dst io.Writer) error {
	zr, err := zip.OpenReader(bundlePath)
	if err != nil {
		return err
	}
	defer zr.Close()
	for _, entry := range zr.File {
		rc, err := entry.Open()
		if err != nil {
			return err
		}
		// ruleid: vygl.go.filesystem.decompression-bomb
		_, err = io.Copy(dst, rc)
		rc.Close()
		if err != nil {
			return err
		}
	}
	return nil
}

func mirrorGzipUpload(src io.Reader, primary, mirror io.Writer) error {
	zr, err := gzip.NewReader(src)
	if err != nil {
		return err
	}
	defer zr.Close()
	capped := io.LimitReader(zr, maxExpandedBytes)
	tee := io.TeeReader(capped, mirror)
	if _, err := io.Copy(primary, tee); err != nil {
		return err
	}
	// drains whatever is left past the cap from the raw reader
	// ruleid: vygl.go.filesystem.decompression-bomb
	_, err = io.Copy(io.Discard, zr)
	return err
}

func storeGzipUploadCapped(src io.Reader, dst io.Writer) error {
	zr, err := gzip.NewReader(src)
	if err != nil {
		return err
	}
	defer zr.Close()
	// ok: vygl.go.filesystem.decompression-bomb
	_, err = io.Copy(dst, io.LimitReader(zr, maxExpandedBytes))
	return err
}

func inflateFrameCapped(frame []byte, dst io.Writer) error {
	zr, err := zlib.NewReader(bytes.NewReader(frame))
	if err != nil {
		return err
	}
	defer zr.Close()
	capped := io.LimitReader(zr, 4<<20)
	// ok: vygl.go.filesystem.decompression-bomb
	_, err = io.Copy(dst, capped)
	return err
}

func previewGzip(src io.Reader, dst io.Writer) error {
	zr, err := gzip.NewReader(src)
	if err != nil {
		return err
	}
	defer zr.Close()
	// ok: vygl.go.filesystem.decompression-bomb
	_, err = io.CopyN(dst, zr, 64*1024)
	if err == io.EOF {
		return nil
	}
	return err
}

func copyPlainUpload(src io.Reader, dst io.Writer) error {
	// ok: vygl.go.filesystem.decompression-bomb
	_, err := io.Copy(dst, src)
	return err
}

func parseGzipBundle(src io.Reader) ([]byte, error) {
	zr, err := gzip.NewReader(src)
	if err != nil {
		return nil, err
	}
	defer zr.Close()
	// reads the whole expanded stream into memory with no cap
	// todoruleid: vygl.go.filesystem.decompression-bomb
	return io.ReadAll(zr)
}
