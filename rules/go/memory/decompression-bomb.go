package ingest

import (
	"compress/bzip2"
	"compress/gzip"
	"compress/zlib"
	"io"
	"os"
)

const maxExpanded = 64 << 20

func unpackUpload(body io.Reader, target *os.File) error {
	gz, err := gzip.NewReader(body)
	if err != nil {
		return err
	}
	defer gz.Close()
	// ruleid: vygl.go.memory.decompression-bomb
	_, err = io.Copy(target, gz)
	return err
}

func unpackArchiveMember(member io.Reader, target io.Writer) error {
	scratch := make([]byte, 32*1024)
	// ruleid: vygl.go.memory.decompression-bomb
	_, err := io.CopyBuffer(target, bzip2.NewReader(member), scratch)
	return err
}

func inflateBlob(blob io.Reader, target io.Writer) error {
	zr, err := zlib.NewReader(blob)
	if err != nil {
		return err
	}
	capped := io.LimitReader(zr, maxExpanded)
	// ok: vygl.go.memory.decompression-bomb
	_, err = io.Copy(target, capped)
	return err
}

func unpackBounded(body io.Reader, target io.Writer) error {
	gz, err := gzip.NewReader(body)
	if err != nil {
		return err
	}
	// ok: vygl.go.memory.decompression-bomb
	_, err = io.CopyN(target, gz, maxExpanded)
	return err
}

func passThrough(body io.Reader, target io.Writer) error {
	// ok: vygl.go.memory.decompression-bomb
	_, err := io.Copy(target, body)
	return err
}
